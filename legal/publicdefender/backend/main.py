from __future__ import annotations

import json
import os
import re
import textwrap
from functools import lru_cache
from pathlib import Path
from typing import Any

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field


BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
FRONTEND_DIR = PROJECT_DIR / "frontend"
STATIC_DIR = FRONTEND_DIR / "static"
TEMPLATE_FILE = FRONTEND_DIR / "templates" / "index.html"
DEFAULT_DATA_DIR = BASE_DIR / "data"

load_dotenv(BASE_DIR / ".env")

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "").strip()
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "").strip() or "claude-3-5-sonnet-20241022"


LANGUAGE_META = {
    "english": {
        "label": "English",
        "disclaimer": "This tool provides legal information and guidance, not legal advice or a lawyer-client relationship.",
        "support": "Take one step at a time. Start with safety, facts, and preserving evidence.",
    },
    "hindi": {
        "label": "Hindi",
        "disclaimer": "Yeh tool kanooni jankari aur margdarshan deta hai, yeh vakil ki salah ya lawyer-client relationship ka badal nahin hai.",
        "support": "Ek ek kadam aage badhiye. Sabse pehle suraksha, facts aur evidence ko bachaiye.",
    },
    "kannada": {
        "label": "Kannada",
        "disclaimer": "Idu kanoonu mahiti mattu margadarshana matra. Idu vakilaru koduva salahige badali alla.",
        "support": "Ondondu hejje munche hogi. Modalu surakshe, nijavada vivara mattu saksigalanannu ulisi.",
    },
}


SECTION_LABELS = {
    "problem_summary": {
        "english": "Problem Summary",
        "hindi": "Samasya Saaransh",
        "kannada": "Samasyeya Saaramsha",
    },
    "legal_understanding": {
        "english": "Legal Understanding",
        "hindi": "Kanooni Samajh",
        "kannada": "Kanoonina Arivu",
    },
    "action_plan": {
        "english": "Step-by-Step Action Plan",
        "hindi": "Kadam Dar Kadam Action Plan",
        "kannada": "Hanta Hantada Kriya Yojane",
    },
    "documents": {
        "english": "Generated Documents",
        "hindi": "Draft Documents",
        "kannada": "Draft Dakhalegalu",
    },
    "insights": {
        "english": "Insights",
        "hindi": "Insights",
        "kannada": "Insights",
    },
    "suggestions": {
        "english": "Smart Suggestions",
        "hindi": "Smart Suggestions",
        "kannada": "Smart Suggestions",
    },
}


CATEGORY_PROFILES: dict[str, dict[str, Any]] = {
    "criminal": {
        "label": "Criminal / police matter",
        "rights_key": "arrest",
        "keywords": [
            "arrest",
            "police",
            "fir",
            "crime",
            "assault",
            "theft",
            "cheating",
            "fraud",
            "threat",
            "violence",
            "accused",
            "bail",
            "complaint",
            "extortion",
        ],
        "why_it_matters": "Criminal matters can affect personal liberty, reputation, and the way evidence is recorded from the very beginning.",
        "possible_outcomes": [
            "Police may register an FIR or diary entry and begin inquiry or investigation.",
            "You may be asked for statements, documents, or a clarifying written complaint.",
            "If the matter escalates, bail, notice, or court hearings may follow.",
        ],
        "risks": [
            "Delay can weaken evidence or make witness recollection less reliable.",
            "Verbal admissions made in panic can complicate your position later.",
            "Unsigned or unread paperwork can create confusion about your actual statement.",
        ],
        "timeline": "Urgent safety steps are immediate. Complaint registration can happen the same day, while investigation often takes weeks or months.",
        "costs": "A basic complaint is usually low-cost. Lawyer fees, notarisation, travel, and certified copies can increase expenses.",
        "authorities": [
            "Local police station / duty officer",
            "Superintendent of Police or DCP office",
            "District Legal Services Authority",
            "Duty Magistrate if police action is refused",
        ],
        "immediate_actions": [
            "Make sure you are safe before discussing the incident in detail.",
            "Write down the timeline: date, time, place, people involved, and witnesses.",
            "Preserve original evidence such as messages, call logs, photos, or medical papers.",
        ],
        "filing_steps": [
            "Prepare a short written complaint in plain language.",
            "Ask for the diary entry number or FIR number after submission.",
            "If the police refuse to register the complaint, escalate it in writing to senior officers.",
        ],
        "smart_suggestions": [
            "Carry one short written chronology so your statement stays consistent.",
            "Take a trusted person with you when visiting the police station if possible.",
            "Ask for copies or acknowledgement receipts for every submission.",
        ],
        "document_types": ["fir_draft", "complaint_letter", "affidavit"],
    },
    "family": {
        "label": "Family matter",
        "rights_key": "family",
        "keywords": [
            "divorce",
            "custody",
            "marriage",
            "maintenance",
            "family",
            "separation",
            "alimony",
            "child",
            "husband",
            "wife",
            "in-laws",
        ],
        "why_it_matters": "Family disputes often involve safety, maintenance, residence, custody, and ongoing communication between parties.",
        "possible_outcomes": [
            "The matter may move toward counselling, mediation, or a formal complaint.",
            "Interim maintenance, child custody, or residence-related relief may be considered.",
            "If violence or threats are involved, criminal or protection remedies may also become relevant.",
        ],
        "risks": [
            "Direct confrontation can escalate the dispute or create pressure on children.",
            "Missing records of money transfers, threats, or residence history can weaken urgent claims.",
            "Delays may affect interim relief, especially where safety or maintenance is involved.",
        ],
        "timeline": "Urgent protective steps can begin immediately. Negotiated resolution may take weeks, while court-led family disputes can take months or longer.",
        "costs": "Costs vary by filing type, city, legal representation, certified copies, travel, and counselling or mediation sessions.",
        "authorities": [
            "Family court",
            "Protection officer or women support cell where relevant",
            "District Legal Services Authority",
            "Police if threats or violence are involved",
        ],
        "immediate_actions": [
            "Prioritise safety if there is any threat of violence or coercion.",
            "Collect marriage, residence, bank, and communication records.",
            "Keep a calm record of key events and dates instead of relying on memory.",
        ],
        "filing_steps": [
            "List the exact relief you want: safety, maintenance, custody, return of belongings, or residence support.",
            "Prepare identity proofs, relationship documents, and a factual timeline.",
            "Use mediation or counselling only if it is safe and voluntary.",
        ],
        "smart_suggestions": [
            "Separate emotional messages from evidence: save the evidence first, then respond.",
            "If children are involved, write down their present schooling, medical, and living arrangements.",
            "Plan for safe communication channels before issuing legal notices.",
        ],
        "document_types": ["complaint_letter", "affidavit", "legal_notice"],
    },
    "employment": {
        "label": "Employment matter",
        "rights_key": "employment",
        "keywords": [
            "salary",
            "wages",
            "employer",
            "job",
            "termination",
            "resignation",
            "hr",
            "salary due",
            "workplace",
            "harassment",
            "pf",
            "gratuity",
            "suspension",
        ],
        "why_it_matters": "Employment disputes often turn on written records such as offer letters, payslips, emails, attendance logs, and company policy documents.",
        "possible_outcomes": [
            "The employer may settle after a structured written complaint or legal notice.",
            "Labour authorities or internal grievance channels may require supporting records.",
            "If discrimination or harassment is involved, parallel complaint processes may apply.",
        ],
        "risks": [
            "Resigning suddenly can affect leverage if salary or service documents are disputed.",
            "Using office systems after a dispute begins may create access or confidentiality issues.",
            "Informal conversations without follow-up emails are harder to prove later.",
        ],
        "timeline": "Internal complaints can move within days. Labour office escalation may take weeks, while contested cases can take several months.",
        "costs": "Initial complaints are often modest in cost. Notice drafting, travel, and representation raise overall expense.",
        "authorities": [
            "HR or internal grievance office",
            "Labour commissioner or labour office",
            "Internal complaints committee where applicable",
            "District Legal Services Authority",
        ],
        "immediate_actions": [
            "Save offer letters, salary slips, attendance records, and email trails.",
            "Write down what happened in chronological order with dates and names.",
            "Avoid deleting workplace chats or documents that support your claim.",
        ],
        "filing_steps": [
            "Send a concise written complaint with the exact issue and remedy requested.",
            "Ask for acknowledgement or a ticket/reference number from HR or the employer.",
            "Escalate to labour authorities if there is no meaningful response.",
        ],
        "smart_suggestions": [
            "Use neutral, factual language in all emails after the dispute begins.",
            "Collect proof of the exact amount due, not just the overall dispute.",
            "If access may be revoked soon, preserve lawfully accessible records immediately.",
        ],
        "document_types": ["employment_complaint", "legal_notice", "affidavit"],
    },
    "housing": {
        "label": "Housing / tenancy matter",
        "rights_key": "tenant",
        "keywords": [
            "rent",
            "tenant",
            "landlord",
            "eviction",
            "deposit",
            "lease",
            "rental",
            "notice",
            "society",
            "flat",
            "apartment",
        ],
        "why_it_matters": "Housing disputes can quickly affect shelter, deposits, utilities, access, and proof of lawful occupation.",
        "possible_outcomes": [
            "The dispute may resolve through written notice, settlement, or refund negotiation.",
            "Police assistance may be relevant if there is unlawful intimidation or lockout.",
            "A civil proceeding may be required if possession or money recovery is contested.",
        ],
        "risks": [
            "Handing over possession without recording condition and meter readings can create new disputes.",
            "Cash payments without receipts weaken refund or arrears claims.",
            "Illegal self-help steps by either side can worsen the position.",
        ],
        "timeline": "Notice and negotiation can start immediately. Recovery or possession disputes may take several months if formal proceedings begin.",
        "costs": "Notice drafting is usually manageable, but court or lawyer costs can rise depending on possession and money claims.",
        "authorities": [
            "Local police for intimidation or illegal lockout concerns",
            "Civil court or rent authority depending on the issue",
            "District Legal Services Authority",
            "Consumer or municipal offices in limited service-related cases",
        ],
        "immediate_actions": [
            "Collect the lease, rent receipts, deposit proof, and utility records.",
            "Photograph the current condition of the property if possession is disputed.",
            "Keep conversations in writing wherever possible.",
        ],
        "filing_steps": [
            "Send a dated written complaint or legal notice describing the dispute clearly.",
            "State the exact amount, possession issue, or conduct you want corrected.",
            "Seek legal aid early if there is risk of unlawful eviction or harassment.",
        ],
        "smart_suggestions": [
            "Use one single document to track rent paid, deposit, repairs, and dates.",
            "Ask for written acknowledgment when returning keys or property items.",
            "If a lockout threat exists, avoid going alone to the premises.",
        ],
        "document_types": ["rental_complaint", "legal_notice", "complaint_letter"],
    },
    "consumer": {
        "label": "Consumer matter",
        "rights_key": "consumer",
        "keywords": [
            "refund",
            "defect",
            "consumer",
            "service",
            "product",
            "seller",
            "warranty",
            "invoice",
            "delivery",
            "subscription",
            "app order",
        ],
        "why_it_matters": "Consumer matters are strongest when the problem, transaction proof, and prior complaints are clearly documented.",
        "possible_outcomes": [
            "A refund, replacement, or service correction may happen after a formal complaint.",
            "Escalation may be possible through consumer grievance platforms or a legal notice.",
            "Compensation can depend on proof of loss and the seller's response.",
        ],
        "risks": [
            "Missing invoices or warranty terms can limit the available remedy.",
            "Verbal assurances without written proof are harder to enforce.",
            "Delays can allow sellers to argue misuse, expiry, or waiver.",
        ],
        "timeline": "Many consumer complaints progress over days or weeks, but contested matters can run much longer.",
        "costs": "Costs are usually moderate at the complaint stage and rise if you move into formal proceedings.",
        "authorities": [
            "Seller or service-provider grievance team",
            "Consumer grievance portal or local consumer forum",
            "District Legal Services Authority",
        ],
        "immediate_actions": [
            "Keep the invoice, order ID, payment proof, and packaging details.",
            "Record when the problem first appeared and every response you received.",
            "Ask for the remedy you want in one sentence: refund, replacement, or repair.",
        ],
        "filing_steps": [
            "Send a short written complaint to the seller or service provider first.",
            "Preserve proof that your complaint was received.",
            "Escalate with the same timeline and documents if there is no resolution.",
        ],
        "smart_suggestions": [
            "Use screenshots with visible dates and order IDs.",
            "Avoid emotional language and keep the remedy request precise.",
            "Write down any financial loss caused by the defect or service failure.",
        ],
        "document_types": ["complaint_letter", "legal_notice"],
    },
    "cyber": {
        "label": "Cyber / digital harm matter",
        "rights_key": "cyber",
        "keywords": [
            "whatsapp",
            "email",
            "cyber",
            "hacked",
            "otp",
            "phishing",
            "instagram",
            "facebook",
            "telegram",
            "online",
            "account",
            "screenshot",
        ],
        "why_it_matters": "Cyber incidents move quickly. Fast preservation of logs, screenshots, and account activity can make a major difference.",
        "possible_outcomes": [
            "Accounts may be secured quickly if platform and police reporting happen in time.",
            "Funds or impersonation damage may still need formal complaint follow-up.",
            "Further misuse can continue if passwords, devices, or linked accounts stay exposed.",
        ],
        "risks": [
            "Editing screenshots or deleting chat history can reduce evidentiary value.",
            "Delayed password changes can allow continuing misuse.",
            "Sharing OTPs or recovery details again can worsen the loss.",
        ],
        "timeline": "Account protection steps should happen immediately. Platform recovery may take hours or days, while formal complaint investigation may take longer.",
        "costs": "Basic complaint steps are often low-cost, but recovery, device forensics, or representation can increase expense.",
        "authorities": [
            "Platform support or account recovery team",
            "Cyber crime reporting portal or cyber police station",
            "District Legal Services Authority",
        ],
        "immediate_actions": [
            "Change passwords and secure linked email or phone accounts immediately.",
            "Take screenshots showing usernames, transaction IDs, and timestamps.",
            "Write down exactly what changed and when you noticed it.",
        ],
        "filing_steps": [
            "Report the account, transaction, or impersonation using the platform's official tools.",
            "Prepare a concise cyber complaint with account identifiers and timeline.",
            "Escalate urgently if bank accounts, identity misuse, or extortion are involved.",
        ],
        "smart_suggestions": [
            "Take screenshots before deleting or blocking the wrongdoer.",
            "List every linked account that may also need password resets.",
            "If money is involved, note transaction IDs separately from screenshots.",
        ],
        "document_types": ["complaint_letter", "fir_draft", "affidavit"],
    },
    "domestic_violence": {
        "label": "Domestic violence / safety matter",
        "rights_key": "women",
        "keywords": [
            "domestic violence",
            "abuse",
            "beating",
            "dowry",
            "threat by husband",
            "threat by in-laws",
            "injury at home",
            "marital abuse",
        ],
        "why_it_matters": "Safety, medical evidence, shelter, money needs, and immediate protection can all become urgent at the same time.",
        "possible_outcomes": [
            "Immediate safety planning and police support may be necessary.",
            "Protection, residence, maintenance, or criminal remedies may apply in parallel.",
            "A formal complaint can help document repeated abuse and threat history.",
        ],
        "risks": [
            "Going back into a dangerous setting without a plan can increase risk.",
            "Untreated injuries and undocumented threats weaken urgent relief requests.",
            "Allowing others to speak for you may distort the facts if the matter escalates.",
        ],
        "timeline": "Safety steps are immediate. Protection-oriented actions may start quickly, but longer disputes can take months.",
        "costs": "Emergency reporting is typically low-cost. Longer legal and shelter support needs vary by location and representation.",
        "authorities": [
            "Police or women help desk",
            "Protection officer or women support cell",
            "Hospital or government medical facility",
            "District Legal Services Authority",
        ],
        "immediate_actions": [
            "Move to a safe location if you are in danger.",
            "Seek medical attention and keep every medical record.",
            "Preserve messages, call logs, photos, and names of witnesses.",
        ],
        "filing_steps": [
            "Prepare a factual written account of what happened, including repeat incidents.",
            "Ask for written acknowledgment when making any complaint.",
            "Seek legal aid quickly if residence, maintenance, or child safety is affected.",
        ],
        "smart_suggestions": [
            "Keep emergency contacts and essential documents together in one place.",
            "Ask a trusted person to hold backup copies of evidence.",
            "Do not minimise repeated threats just because each individual incident seems small.",
        ],
        "document_types": ["complaint_letter", "fir_draft", "affidavit"],
    },
    "civil": {
        "label": "General civil matter",
        "rights_key": "constitutional",
        "keywords": [
            "notice",
            "dispute",
            "agreement",
            "payment",
            "property",
            "contract",
            "money",
            "civil",
            "boundary",
            "ownership",
        ],
        "why_it_matters": "Civil disputes usually depend on documents, timelines, written demands, and proof of loss or entitlement.",
        "possible_outcomes": [
            "The matter may settle through a written notice or negotiation.",
            "Mediation can narrow the dispute before a formal case begins.",
            "If settlement fails, a civil filing may be required.",
        ],
        "risks": [
            "Missing contracts, receipts, or title records can make relief harder to prove.",
            "Waiting too long may affect leverage and evidence quality.",
            "Informal settlements without records can create fresh disputes.",
        ],
        "timeline": "Written demand and negotiation can start quickly. Formal civil proceedings often take longer than parties expect.",
        "costs": "Costs depend on the claim value, filing stage, representation, document certification, and travel.",
        "authorities": [
            "Civil court or local authority linked to the dispute",
            "District Legal Services Authority",
            "Mediation centre where available",
        ],
        "immediate_actions": [
            "Collect the agreement, receipts, messages, and identification of the parties.",
            "Write down the exact loss, demand, or breach in one page.",
            "Preserve originals and keep working copies ready for submissions.",
        ],
        "filing_steps": [
            "Send a clear written demand or complaint first when appropriate.",
            "State the timeline, documents, and exact relief requested.",
            "Use mediation if it is likely to save time and cost without compromising safety.",
        ],
        "smart_suggestions": [
            "Separate facts, evidence, and the relief you want into three short lists.",
            "If money is involved, calculate the claim amount before sending notices.",
            "Preserve original signed papers carefully and submit copies unless specifically required otherwise.",
        ],
        "document_types": ["complaint_letter", "legal_notice", "affidavit"],
    },
}


RIGHTS_LIBRARY: dict[str, dict[str, Any]] = {
    "arrest": {
        "title": "Arrest and detention rights",
        "summary": "These are the baseline protections to remember if police questioning, arrest, or custody is involved.",
        "rights": [
            "You have a right to know the basis of the action taken against you.",
            "You should ask for the complaint number, FIR number, or written reference wherever possible.",
            "You should inform a trusted person and seek legal aid quickly if liberty is at risk.",
            "You should not sign statements or papers you do not understand.",
        ],
        "steps": [
            "Ask the officer to identify the legal basis of the complaint or arrest-related action.",
            "Request written acknowledgment, section details, and the next procedural step.",
            "Contact the District Legal Services Authority or a lawyer immediately if detention becomes likely.",
        ],
        "references": [
            ("constitution", 20),
            ("constitution", 21),
            ("constitution", 22),
            ("crpc", 41),
            ("crpc", 50),
            ("crpc", 57),
            ("crpc", 154),
        ],
    },
    "women": {
        "title": "Women's safety and dignity rights",
        "summary": "Safety, equality, and dignity concerns should be taken seriously from the first complaint onward.",
        "rights": [
            "You can ask for respectful treatment and safe recording of your complaint.",
            "Threats, coercion, or repeated harassment should be documented, not normalised.",
            "You should preserve medical, digital, and witness evidence as early as possible.",
            "You can seek legal aid even if you cannot afford private representation.",
        ],
        "steps": [
            "Write down the most recent incident and any repeated pattern of abuse.",
            "Keep medical papers, photographs, and phone evidence together.",
            "Seek immediate safety planning before negotiating if violence is involved.",
        ],
        "references": [
            ("constitution", 14),
            ("constitution", 15),
            ("constitution", 21),
            ("crpc", 154),
            ("crpc", 160),
            ("crpc", 164),
        ],
    },
    "family": {
        "title": "Family process and dignity rights",
        "summary": "Family disputes should be approached with clarity, safety, and a documented record of what relief is actually needed.",
        "rights": [
            "You can ask for fair treatment, safe participation, and a record of your submissions.",
            "Maintenance, residence, custody, and safety concerns should be separated clearly in your paperwork.",
            "A calm factual record is more useful than long emotional exchanges.",
        ],
        "steps": [
            "List the exact interim and long-term relief you need.",
            "Collect identity, relationship, residence, and expense records.",
            "Use mediation only if it is safe and likely to help.",
        ],
        "references": [
            ("constitution", 14),
            ("constitution", 15),
            ("constitution", 21),
        ],
    },
    "employment": {
        "title": "Workplace fairness rights",
        "summary": "Employment conflicts are strongest when written records clearly show service conditions, pay, and the disputed action.",
        "rights": [
            "You can ask for the employer's written reason, policy basis, or response timeline.",
            "You should keep pay, attendance, and communication records in one place.",
            "You can seek help through internal grievance or labour channels if private requests fail.",
        ],
        "steps": [
            "Preserve pay records, contract papers, and emails before access changes.",
            "State the exact unpaid amount, wrongful action, or harassment concern.",
            "Escalate in writing if the first complaint is ignored.",
        ],
        "references": [
            ("constitution", 14),
            ("constitution", 16),
            ("constitution", 21),
            ("constitution", 23),
        ],
    },
    "tenant": {
        "title": "Housing and tenancy safeguards",
        "summary": "Occupation, deposit, and utility disputes are easier to explain when the payment trail and possession history are organised.",
        "rights": [
            "You should ask for written communication about notices, deposits, and possession issues.",
            "You should not give up keys or possession without recording what was returned and when.",
            "Threats or illegal lockout concerns should be documented immediately.",
        ],
        "steps": [
            "Collect rent proof, lease copies, and property condition photos.",
            "Put your demand in one dated written complaint or notice.",
            "Seek help quickly if access, shelter, or belongings are at risk.",
        ],
        "references": [
            ("constitution", 14),
            ("constitution", 21),
        ],
    },
    "consumer": {
        "title": "Consumer fairness protections",
        "summary": "Consumer complaints are strongest when the transaction proof, product issue, and prior complaint trail are all available.",
        "rights": [
            "You can ask for a clear response on refund, replacement, or service correction.",
            "You should preserve invoices, screenshots, warranties, and complaint numbers.",
            "Your remedy request should be specific and backed by proof of loss.",
        ],
        "steps": [
            "Collect invoices, order IDs, and all service communication.",
            "Send one precise written complaint stating the remedy requested.",
            "Escalate using the same timeline and records if there is no action.",
        ],
        "references": [
            ("constitution", 14),
            ("constitution", 21),
        ],
    },
    "cyber": {
        "title": "Digital safety rights",
        "summary": "Digital harm matters move fast, so evidence preservation and account security must happen early.",
        "rights": [
            "You should secure linked accounts and preserve screenshots before deleting content.",
            "You should keep transaction IDs, handles, device details, and timestamps.",
            "Urgent reporting matters if money, impersonation, or extortion is involved.",
        ],
        "steps": [
            "Change passwords and lock down linked accounts first.",
            "Preserve screenshots and complaint IDs before blocking or deleting anything.",
            "Prepare a short cyber incident timeline for formal reporting.",
        ],
        "references": [
            ("constitution", 21),
            ("crpc", 154),
        ],
    },
    "constitutional": {
        "title": "Basic constitutional protections",
        "summary": "Fair treatment, equality, and liberty are useful reference points when any formal process begins.",
        "rights": [
            "You can ask for fair treatment and a proper record of your complaint or response.",
            "You should preserve facts and documents before the dispute grows.",
            "You can seek free legal aid if private representation is not affordable.",
        ],
        "steps": [
            "List the exact issue, dates, parties, and documents.",
            "Put your first request or complaint in writing.",
            "Escalate with the same record if the first authority does not respond.",
        ],
        "references": [
            ("constitution", 14),
            ("constitution", 19),
            ("constitution", 21),
        ],
    },
}


EVIDENCE_LIBRARY = {
    "criminal": [
        "Timeline of events with date, time, place, and names",
        "Photos, videos, medical records, or damage proof if relevant",
        "Call logs, screenshots, audio, or messages connected to the incident",
        "Names and phone numbers of witnesses",
    ],
    "family": [
        "Marriage or relationship records and identity proof",
        "Expense records, bank transfers, and household contribution proof",
        "Messages, threat records, or proof of repeated incidents",
        "Child-related records: school, medical, and living arrangement details",
    ],
    "employment": [
        "Offer letter, appointment letter, or contract copy",
        "Payslips, bank credits, attendance logs, or salary sheet",
        "HR emails, notices, warning letters, or grievance records",
        "Proof of unpaid dues, target changes, or discriminatory treatment",
    ],
    "housing": [
        "Lease or rent agreement",
        "Deposit proof, rent receipts, and utility bills",
        "Photos or videos showing property condition",
        "Written messages about eviction, refund, or access issues",
    ],
    "consumer": [
        "Invoice, order ID, payment proof, and warranty details",
        "Screenshots of product listing or service promise",
        "Complaint ticket numbers or support chat history",
        "Photos or videos showing the defect or service failure",
    ],
    "cyber": [
        "Screenshots with visible handles, amounts, IDs, and timestamps",
        "Linked account details and device/session notifications",
        "Transaction IDs or bank reference numbers",
        "Platform complaint numbers and support acknowledgements",
    ],
    "domestic_violence": [
        "Medical records, prescriptions, or injury photographs",
        "Threat messages, call logs, or witness details",
        "Identity and residence-related documents",
        "A written chronology of repeated incidents",
    ],
    "civil": [
        "Agreement, title document, receipt, or payment proof",
        "Messages and notices exchanged between parties",
        "Photos, measurements, or other proof linked to the dispute",
        "A one-page note of the exact loss or demand",
    ],
}


COUNTERPART_GUIDANCE = {
    "police": {
        "open": "I want to give a clear complaint and I would like an acknowledgment or reference number after submission.",
        "follow_up": "Please note the date, time, names involved, and the documents I am submitting today.",
        "boundary": "I will cooperate, but I want to read anything before I sign it.",
    },
    "landlord": {
        "open": "I want to resolve this calmly. I am documenting the rent, deposit, and notice timeline clearly.",
        "follow_up": "Please confirm your position in writing so there is no misunderstanding later.",
        "boundary": "I do not agree to informal changes without written confirmation.",
    },
    "employer": {
        "open": "I am raising a formal concern and would like a written response with the policy basis or next step.",
        "follow_up": "Here is the timeline and the specific remedy I am requesting.",
        "boundary": "I want this issue addressed respectfully and through the proper channel.",
    },
    "court": {
        "open": "I would like to present the facts briefly and clearly.",
        "follow_up": "These are the documents and dates that support my request.",
        "boundary": "If needed, I would like time or legal aid to present my case properly.",
    },
    "official": {
        "open": "I am here to file or follow up on a formal grievance, and I need the next step explained clearly.",
        "follow_up": "Please tell me which document, counter, or authority I should approach next.",
        "boundary": "I would like an acknowledgment or written reason if my request cannot be processed today.",
    },
}


SOURCE_LABELS = {
    "ipc": "Indian Penal Code",
    "crpc": "Code of Criminal Procedure",
    "constitution": "Constitution of India",
}


def normalise_language(language: str | None) -> str:
    value = (language or "english").strip().lower()
    return value if value in LANGUAGE_META else "english"


def label_for(section_key: str, language: str) -> str:
    return SECTION_LABELS.get(section_key, {}).get(language, SECTION_LABELS.get(section_key, {}).get("english", section_key))


def clamp(value: int, lower: int, upper: int) -> int:
    return max(lower, min(upper, value))


def clean_user_text(text: str | None) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def repair_source_text(value: Any) -> str:
    text = str(value or "").replace("\r\n", "\n")
    if any(token in text for token in ("â", "Â", "€™", "€")):
        try:
            text = text.encode("latin1").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass
    text = text.replace("\xa0", " ")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def compact_text(text: str, limit: int = 240) -> str:
    collapsed = re.sub(r"\s+", " ", text).strip()
    if len(collapsed) <= limit:
        return collapsed
    return collapsed[: limit - 3].rstrip() + "..."


def snippet_for(text: str, query: str, limit: int = 260) -> str:
    if not text:
        return ""
    body = re.sub(r"\s+", " ", text).strip()
    needle = clean_user_text(query).lower()
    if not needle:
        return compact_text(body, limit=limit)
    lower = body.lower()
    index = lower.find(needle)
    if index == -1:
        return compact_text(body, limit=limit)
    start = max(0, index - 70)
    end = min(len(body), index + limit - 20)
    snippet = body[start:end].strip()
    if start > 0:
        snippet = "..." + snippet
    if end < len(body):
        snippet = snippet + "..."
    return snippet


def resolve_data_path(env_key: str, filename: str) -> Path:
    configured = os.getenv(env_key, "").strip()
    if configured:
        path = Path(configured)
        if path.exists():
            return path
    local_path = DEFAULT_DATA_DIR / filename
    if local_path.exists():
        return local_path
    fallbacks = [
        Path.home() / "Downloads" / filename,
        Path(r"C:\Users\ABHIJITH\Downloads") / filename,
    ]
    for candidate in fallbacks:
        if candidate.exists():
            return candidate
    return local_path


def normalise_legal_key(value: Any) -> str:
    text = clean_user_text(str(value or "0"))
    return text or "0"


class LegalCorpus:
    def __init__(self) -> None:
        self.records: list[dict[str, Any]] = []
        self.by_source: dict[str, list[dict[str, Any]]] = {"ipc": [], "crpc": [], "constitution": []}
        self.by_reference: dict[tuple[str, str], dict[str, Any]] = {}
        self._load_source("ipc", resolve_data_path("IPC_DATA_PATH", "ipc.json"))
        self._load_source("crpc", resolve_data_path("CRPC_DATA_PATH", "crpc.json"))
        self._load_source("constitution", resolve_data_path("CONSTITUTION_DATA_PATH", "constitution_of_india.json"))

    def _load_source(self, source: str, path: Path) -> None:
        if not path.exists():
            raise FileNotFoundError(f"Missing legal dataset: {path}")
        raw_items = json.loads(path.read_text(encoding="utf-8"))
        for item in raw_items:
            record = self._normalise_record(source, item)
            self.records.append(record)
            self.by_source[source].append(record)
            self.by_reference[(source, record["key"])] = record

    def _normalise_record(self, source: str, item: dict[str, Any]) -> dict[str, Any]:
        if source == "ipc":
            key = normalise_legal_key(item.get("Section"))
            title = repair_source_text(item.get("section_title"))
            body = repair_source_text(item.get("section_desc"))
            chapter = item.get("chapter")
            chapter_title = repair_source_text(item.get("chapter_title"))
            citation = f"IPC Section {key}"
        elif source == "crpc":
            key = normalise_legal_key(item.get("section"))
            title = repair_source_text(item.get("section_title"))
            body = repair_source_text(item.get("section_desc"))
            chapter = item.get("chapter")
            chapter_title = ""
            citation = f"CrPC Section {key}"
        else:
            key = normalise_legal_key(item.get("article"))
            title = repair_source_text(item.get("title"))
            body = repair_source_text(item.get("description"))
            chapter = None
            chapter_title = ""
            citation = "Constitution Preamble" if key == "0" else f"Constitution Article {key}"

        tags = [source, SOURCE_LABELS[source].lower(), title.lower()]
        if chapter_title:
            tags.append(chapter_title.lower())

        return {
            "id": f"{source}:{key}",
            "source": source,
            "source_label": SOURCE_LABELS[source],
            "key": key,
            "title": title,
            "body": body,
            "citation": citation,
            "chapter": chapter,
            "chapter_title": chapter_title,
            "tags": tags,
            "title_lower": title.lower(),
            "body_lower": body.lower(),
        }

    def counts(self) -> dict[str, int]:
        return {name: len(records) for name, records in self.by_source.items()}

    def get_reference(self, source: str, key: Any) -> dict[str, Any] | None:
        record = self.by_reference.get((source, normalise_legal_key(key)))
        if not record:
            return None
        return {
            "id": record["id"],
            "source": record["source"],
            "source_label": record["source_label"],
            "key": record["key"],
            "citation": record["citation"],
            "title": record["title"],
            "snippet": compact_text(record["body"]),
        }

    def search(self, query: str, source: str | None = None, limit: int = 8) -> list[dict[str, Any]]:
        cleaned_query = clean_user_text(query).lower()
        tokens = [token for token in re.findall(r"[a-z0-9]+", cleaned_query) if len(token) > 2]
        if not tokens and cleaned_query:
            tokens = [cleaned_query]

        candidates = self.by_source.get(source, self.records) if source else self.records
        ranked: list[tuple[int, dict[str, Any]]] = []
        for record in candidates:
            score = 0
            if cleaned_query and cleaned_query in record["title_lower"]:
                score += 10
            if cleaned_query and cleaned_query in record["body_lower"]:
                score += 6
            tag_space = " ".join(record["tags"])
            for token in tokens:
                if token in record["title_lower"]:
                    score += 5
                if token in record["body_lower"]:
                    score += 2
                if token in tag_space:
                    score += 1
            if score <= 0:
                continue
            ranked.append(
                (
                    score,
                    {
                        "id": record["id"],
                        "source": record["source"],
                        "source_label": record["source_label"],
                        "key": record["key"],
                        "citation": record["citation"],
                        "title": record["title"],
                        "chapter": record["chapter"],
                        "chapter_title": record["chapter_title"],
                        "snippet": snippet_for(record["body"], cleaned_query),
                    },
                )
            )

        ranked.sort(key=lambda item: (-item[0], item[1]["citation"]))
        return [item[1] for item in ranked[:limit]]


@lru_cache(maxsize=1)
def get_corpus() -> LegalCorpus:
    return LegalCorpus()


class ChatTurn(BaseModel):
    role: str
    content: str


class AnalyzeRequest(BaseModel):
    issue: str = Field(..., min_length=8)
    location: str = Field(default="India")
    urgency: str = Field(default="medium")
    documents: list[str] = Field(default_factory=list)
    preferred_language: str = Field(default="english")
    extra_details: str = Field(default="")


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=2)
    issue: str = Field(default="")
    location: str = Field(default="India")
    urgency: str = Field(default="medium")
    documents: list[str] = Field(default_factory=list)
    preferred_language: str = Field(default="english")
    history: list[ChatTurn] = Field(default_factory=list)


class DocumentRequest(BaseModel):
    document_type: str = Field(..., min_length=2)
    issue: str = Field(..., min_length=5)
    facts: str = Field(..., min_length=10)
    location: str = Field(default="India")
    urgency: str = Field(default="medium")
    documents: list[str] = Field(default_factory=list)
    preferred_language: str = Field(default="english")
    user_name: str = Field(default="[Your Name]")
    respondent_name: str = Field(default="[Other Party Name]")
    relief_sought: str = Field(default="")
    document_details: dict[str, Any] = Field(default_factory=dict)


class ConversationRequest(BaseModel):
    issue: str = Field(..., min_length=5)
    location: str = Field(default="India")
    urgency: str = Field(default="medium")
    documents: list[str] = Field(default_factory=list)
    preferred_language: str = Field(default="english")
    counterpart: str = Field(default="official")
    goal: str = Field(default="understand next steps")
    tone: str = Field(default="calm")


def infer_category(issue_text: str) -> str:
    lowered = clean_user_text(issue_text).lower()
    best_key = "civil"
    best_score = 0
    for category, profile in CATEGORY_PROFILES.items():
        score = 0
        for keyword in profile["keywords"]:
            if keyword in lowered:
                score += 4 if " " in keyword else 2
        if score > best_score:
            best_key = category
            best_score = score
    return best_key


def build_rights_bundle(category: str, language: str) -> dict[str, Any]:
    corpus = get_corpus()
    normalised = clean_user_text(category).lower().replace("-", "_").replace(" ", "_")
    if normalised in CATEGORY_PROFILES:
        normalised = CATEGORY_PROFILES[normalised]["rights_key"]
    if normalised not in RIGHTS_LIBRARY:
        normalised = "constitutional"
    template = RIGHTS_LIBRARY[normalised]
    references = [corpus.get_reference(source, key) for source, key in template["references"]]
    return {
        "category": normalised,
        "title": template["title"],
        "summary": template["summary"],
        "rights": template["rights"],
        "steps": template["steps"],
        "references": [reference for reference in references if reference],
        "language": language,
        "disclaimer": LANGUAGE_META[language]["disclaimer"],
    }


def build_document_checklist(category: str, documents: list[str], issue_text: str) -> list[str]:
    checklist = list(EVIDENCE_LIBRARY.get(category, EVIDENCE_LIBRARY["civil"]))
    lowered = issue_text.lower()
    keyword_map = {
        "screenshot": "Screenshots with visible dates and sender names",
        "message": "Export or preserve original chats rather than rewritten summaries",
        "injury": "Medical papers, prescriptions, and photographs of injuries",
        "salary": "Bank statements showing salary credits or missing payments",
        "rent": "Rent receipts, bank transfers, and deposit proof",
        "passport": "Government ID and any travel or identity-related papers",
    }
    for keyword, evidence in keyword_map.items():
        if keyword in lowered and evidence not in checklist:
            checklist.append(evidence)
    for item in documents:
        cleaned = clean_user_text(item)
        if cleaned and cleaned not in checklist:
            checklist.append(cleaned)
    return checklist


def build_help_options(category: str, location: str) -> list[dict[str, str]]:
    city = clean_user_text(location) or "your district"
    options = [
        {
            "title": f"District Legal Services Authority in {city}",
            "description": "Ask for free or low-cost legal aid, filing support, and first-step guidance.",
        }
    ]
    if category in {"criminal", "domestic_violence", "cyber"}:
        options.append(
            {
                "title": f"Police or specialised complaint desk in {city}",
                "description": "Useful for FIR/complaint intake, safety concerns, cyber reporting, or threat escalation.",
            }
        )
    if category in {"family", "domestic_violence"}:
        options.append(
            {
                "title": f"Women support cell or family support desk in {city}",
                "description": "Useful when safety, residence, repeated threats, or counselling support is relevant.",
            }
        )
    if category == "employment":
        options.append(
            {
                "title": f"Labour office in {city}",
                "description": "Useful for unpaid salary, termination, service records, or grievance escalation.",
            }
        )
    return options


def calculate_strength_score(issue_text: str, documents: list[str], matched_laws: list[dict[str, Any]], urgency: str) -> int:
    words = len(clean_user_text(issue_text).split())
    score = 32
    score += min(words, 45) // 3
    score += min(len(documents) * 8, 24)
    score += min(len(matched_laws) * 4, 16)
    if any(char.isdigit() for char in issue_text):
        score += 6
    if urgency.lower() == "high":
        score += 3
    if len(issue_text) < 40:
        score -= 6
    return clamp(score, 18, 93)


def strength_label(score: int) -> str:
    if score >= 75:
        return "Strongly documented start"
    if score >= 55:
        return "Moderate but improvable"
    return "Needs more evidence and clarity"


def build_risk_analyzer(category: str, issue_text: str) -> dict[str, str]:
    profile = CATEGORY_PROFILES[category]
    short_issue = compact_text(issue_text, limit=120)
    return {
        "best_case": f"With timely documentation and the right filing path, the matter around '{short_issue}' could move toward acknowledgement, interim protection, or settlement relatively early.",
        "moderate_case": f"The issue may proceed, but you could face follow-up visits, document requests, or delays before a meaningful order or resolution appears.",
        "worst_case": f"If evidence is not preserved or the first filing is weak, the dispute could stall, escalate, or force a longer and more expensive process. Main risk area: {profile['risks'][0]}",
    }


def build_summary(issue_text: str, category: str, location: str, urgency: str) -> dict[str, Any]:
    profile = CATEGORY_PROFILES[category]
    clean_issue = clean_user_text(issue_text)
    return {
        "plain_summary": f"This appears to be a {profile['label'].lower()} based on the facts you shared from {clean_user_text(location) or 'India'}. Priority level: {urgency.lower()}.",
        "simple_summary": compact_text(clean_issue, limit=180),
        "legal_category": profile["label"],
    }


def build_action_plan(category: str, evidence_checklist: list[str]) -> list[dict[str, Any]]:
    profile = CATEGORY_PROFILES[category]
    return [
        {"step": 1, "title": "Immediate actions", "items": profile["immediate_actions"]},
        {"step": 2, "title": "Filing or reporting process", "items": profile["filing_steps"]},
        {"step": 3, "title": "Required documents", "items": evidence_checklist[:6]},
        {"step": 4, "title": "Authorities or offices to visit", "items": profile["authorities"]},
        {"step": 5, "title": "Expected timeline", "items": [profile["timeline"]]},
        {"step": 6, "title": "Estimated costs", "items": [profile["costs"]]},
    ]


def build_scripts(category: str) -> dict[str, list[str]]:
    if category in {"criminal", "domestic_violence", "cyber"}:
        police_script = [
            "I want to give a factual complaint and receive an acknowledgment or reference number.",
            "Please note the date, time, people involved, and the documents I am submitting.",
            "I would like to read any statement carefully before I sign it.",
        ]
    else:
        police_script = [
            "I am here to understand the correct complaint path for this issue.",
            "Please tell me whether this should be recorded here or before another authority.",
            "Kindly note my concern in writing if possible.",
        ]

    return {
        "police_or_official_script": police_script,
        "do_list": [
            "Keep facts, dates, names, and documents in one folder.",
            "Ask for acknowledgment receipts or complaint references.",
            "Take a calm written chronology with you before any meeting.",
        ],
        "dont_list": [
            "Do not sign papers you do not understand.",
            "Do not delete original chats, emails, or photographs.",
            "Do not exaggerate facts. Accurate detail is more useful than dramatic language.",
        ],
    }


def recommended_documents(category: str) -> list[dict[str, str]]:
    label_map = {
        "fir_draft": "FIR Draft",
        "complaint_letter": "Complaint Letter",
        "legal_notice": "Legal Notice",
        "affidavit": "Affidavit",
        "rti_application": "RTI Application",
        "rental_complaint": "Rental Complaint",
        "employment_complaint": "Employment Complaint",
    }
    return [
        {"id": doc_type, "label": label_map.get(doc_type, doc_type.replace("_", " ").title())}
        for doc_type in CATEGORY_PROFILES[category]["document_types"]
    ]


def build_case_analysis(issue_text: str, location: str, urgency: str, documents: list[str], language: str, extra_details: str = "") -> dict[str, Any]:
    merged_issue = " ".join(part for part in [issue_text, extra_details] if clean_user_text(part))
    category = infer_category(merged_issue)
    profile = CATEGORY_PROFILES[category]
    rights = build_rights_bundle(profile["rights_key"], language)
    corpus = get_corpus()
    matched_laws = corpus.search(merged_issue or issue_text, limit=6)
    evidence = build_document_checklist(category, documents, merged_issue or issue_text)
    score = calculate_strength_score(merged_issue or issue_text, documents, matched_laws, urgency)
    scripts = build_scripts(category)
    return {
        "problem_summary": build_summary(merged_issue or issue_text, category, location, urgency),
        "legal_understanding": {
            "what_happened": compact_text(merged_issue or issue_text, limit=220),
            "why_it_matters_legally": profile["why_it_matters"],
            "possible_outcomes": profile["possible_outcomes"],
            "risks_involved": profile["risks"],
            "possible_rights_involved": rights["rights"][:4],
        },
        "step_by_step_action_plan": build_action_plan(category, evidence),
        "generated_documents": recommended_documents(category),
        "insights": {
            "case_strength_score": score,
            "strength_label": strength_label(score),
            "risk_analyzer": build_risk_analyzer(category, merged_issue or issue_text),
            "timeline_predictor": profile["timeline"],
            "estimated_costs": profile["costs"],
            "evidence_checklist": evidence,
        },
        "smart_suggestions": profile["smart_suggestions"],
        "rights_awareness": rights,
        "what_to_say_scripts": scripts["police_or_official_script"],
        "dos_and_donts": {
            "dos": scripts["do_list"],
            "donts": scripts["dont_list"],
        },
        "nearby_help_finder": build_help_options(category, location),
        "matched_laws": matched_laws,
        "language": language,
        "emotional_support": LANGUAGE_META[language]["support"],
        "disclaimer": LANGUAGE_META[language]["disclaimer"],
    }


def build_document_title(document_type: str) -> str:
    return {
        "fir_draft": "Draft Complaint for FIR Registration",
        "complaint_letter": "General Complaint Letter",
        "legal_notice": "Basic Legal Notice Draft",
        "affidavit": "Simple Affidavit Draft",
        "rti_application": "RTI Application Draft",
        "rental_complaint": "Rental / Tenancy Complaint Draft",
        "employment_complaint": "Employment Complaint Draft",
    }.get(document_type, "Draft Legal Document")


def generate_document_text(payload: DocumentRequest, category: str) -> str:
    details = payload.document_details
    incident_date = clean_user_text(str(details.get("incident_date", "[Date]")))
    incident_place = clean_user_text(str(details.get("incident_place", "[Place]")))
    address = clean_user_text(str(details.get("address", "[Address]")))
    police_station = clean_user_text(str(details.get("police_station", "[Police Station]")))
    authority = clean_user_text(str(details.get("authority", "[Authority / Office]")))
    subject_line = clean_user_text(str(details.get("subject", payload.issue)))
    relief = clean_user_text(payload.relief_sought or details.get("relief_sought") or "appropriate legal action and written acknowledgment")

    templates = {
        "fir_draft": f"""
To,
The Station House Officer
{police_station}
{payload.location}

Subject: Request to register FIR regarding {subject_line}

Respected Sir/Madam,

I, {payload.user_name}, residing at {address}, respectfully state that on/about {incident_date} at {incident_place}, the following incident took place:

{payload.facts}

This matter requires urgent attention. I request that my complaint be recorded properly, the relevant sections be applied after due inquiry, and a copy or reference number be provided to me.

Key supporting material available:
{chr(10).join(f"- {item}" for item in (payload.documents or ['[List documents here]']))}

Relief sought:
- {relief}

Kindly take action in accordance with law and inform me of the next procedural steps.

Sincerely,
{payload.user_name}
Contact: [Phone Number]
Date: [Today's Date]
Place: {payload.location}
""",
        "complaint_letter": f"""
To,
{authority}
{payload.location}

Subject: Complaint regarding {subject_line}

Respected Sir/Madam,

I am writing to place on record the following grievance:

{payload.facts}

Issue category: {CATEGORY_PROFILES[category]['label']}
Location: {payload.location}
Urgency: {payload.urgency}

I request that the matter be examined and that I be informed about the next step, required documents, and any acknowledgment/reference number.

Documents available:
{chr(10).join(f"- {item}" for item in (payload.documents or ['[List documents here]']))}

Requested relief:
- {relief}

Thank you.

Sincerely,
{payload.user_name}
Address: {address}
Contact: [Phone Number]
Date: [Today's Date]
""",
        "legal_notice": f"""
LEGAL NOTICE

From:
{payload.user_name}
{address}

To:
{payload.respondent_name}
[Respondent Address]

Subject: Notice regarding {subject_line}

Sir/Madam,

Under instructions and on behalf of my factual position, I state the following:

1. {payload.facts}
2. Despite prior communication, the issue remains unresolved.
3. The conduct complained of has caused legal and practical hardship.

You are hereby called upon to:
- {relief}
- Respond in writing within [X] days from receipt of this notice.

If you fail to respond or resolve the matter, further legal steps may be considered as available in law.

This draft should be reviewed and customised before formal use.

Sincerely,
{payload.user_name}
Date: [Today's Date]
Place: {payload.location}
""",
        "affidavit": f"""
AFFIDAVIT

I, {payload.user_name}, residing at {address}, do hereby solemnly affirm and state as follows:

1. That I am the deponent in this matter and I am competent to swear this affidavit.
2. That the facts stated below are true to my knowledge:
   {payload.facts}
3. That the following documents support my statement:
{chr(10).join(f"   - {item}" for item in (payload.documents or ['[List documents here]']))}
4. That I seek the following relief or action:
   {relief}

Verified at {payload.location} on [Today's Date].

Deponent:
{payload.user_name}
""",
        "rti_application": f"""
To,
The Public Information Officer
{authority}
{payload.location}

Subject: Application under the Right to Information Act

Sir/Madam,

Kindly provide the following information/documents related to {subject_line}:

1. [Specific information requested]
2. [Certified copies requested]
3. [Status / action taken details requested]

Background for context:
{payload.facts}

I am enclosing the prescribed application details and request a response within the statutory timeline.

Applicant:
{payload.user_name}
Address: {address}
Date: [Today's Date]
Place: {payload.location}
""",
        "rental_complaint": f"""
To,
{payload.respondent_name}
[Landlord / Property Manager Address]

Subject: Complaint regarding tenancy issue - {subject_line}

Sir/Madam,

I, {payload.user_name}, state that the following tenancy-related issue requires attention:

{payload.facts}

Relevant details:
- Property / premises: {incident_place}
- Deposit / payment issue: [Add amount if relevant]
- Requested resolution: {relief}

Please resolve this matter and confirm your response in writing within a reasonable time.

Sincerely,
{payload.user_name}
Address: {address}
Date: [Today's Date]
Place: {payload.location}
""",
        "employment_complaint": f"""
To,
The HR / Grievance Officer
{payload.respondent_name}

Subject: Employment grievance regarding {subject_line}

Sir/Madam,

I am submitting this complaint regarding the following employment-related issue:

{payload.facts}

Employment details:
- Employee name: {payload.user_name}
- Work location: {payload.location}
- Urgency: {payload.urgency}

I request the following relief:
- {relief}

Supporting records available:
{chr(10).join(f"- {item}" for item in (payload.documents or ['[List documents here]']))}

Please provide a written response and next steps at the earliest.

Sincerely,
{payload.user_name}
Contact: [Phone Number]
Date: [Today's Date]
""",
    }

    return textwrap.dedent(templates.get(payload.document_type, templates["complaint_letter"])).strip()


def build_conversation_script(payload: ConversationRequest, category: str) -> list[dict[str, str]]:
    counterpart = clean_user_text(payload.counterpart).lower()
    guidance = COUNTERPART_GUIDANCE.get(counterpart, COUNTERPART_GUIDANCE["official"])
    issue = compact_text(payload.issue, limit=120)
    return [
        {"speaker": "You", "line": guidance["open"]},
        {"speaker": counterpart.title(), "line": f"Please explain the issue briefly. What exactly happened regarding '{issue}'?"},
        {"speaker": "You", "line": f"The issue is: {issue}. I have documents/evidence and I want to understand the correct next step."},
        {"speaker": counterpart.title(), "line": "What documents or proof do you have with you right now?"},
        {"speaker": "You", "line": guidance["follow_up"]},
        {"speaker": counterpart.title(), "line": "We will review this and tell you the filing or follow-up process."},
        {"speaker": "You", "line": guidance["boundary"]},
    ]


def format_chat_response(message: str, analysis: dict[str, Any], language: str) -> str:
    summary = analysis["problem_summary"]
    understanding = analysis["legal_understanding"]
    insights = analysis["insights"]
    action_plan = analysis["step_by_step_action_plan"][:3]
    matched_laws = analysis["matched_laws"][:3]

    lines = [
        f"{label_for('problem_summary', language)}",
        f"- {summary['plain_summary']}",
        f"- User issue: {compact_text(message, limit=160)}",
        "",
        f"{label_for('legal_understanding', language)}",
        f"- Why it matters: {understanding['why_it_matters_legally']}",
        f"- Rights involved: {', '.join(understanding['possible_rights_involved'][:3])}",
        "",
        f"{label_for('action_plan', language)}",
    ]
    for step in action_plan:
        lines.append(f"{step['step']}. {step['title']}: {step['items'][0]}")

    lines.extend(
        [
            "",
            f"{label_for('insights', language)}",
            f"- Case strength score: {insights['case_strength_score']}/100 ({insights['strength_label']})",
            f"- Timeline: {insights['timeline_predictor']}",
            "",
            f"{label_for('suggestions', language)}",
        ]
    )
    for suggestion in analysis["smart_suggestions"][:3]:
        lines.append(f"- {suggestion}")

    if matched_laws:
        lines.extend(["", "Key references"])
        for law in matched_laws:
            lines.append(f"- {law['citation']}: {law['title']}")

    lines.extend(["", LANGUAGE_META[language]["disclaimer"]])
    return "\n".join(lines)


async def call_anthropic(system_prompt: str, user_prompt: str) -> str | None:
    if not ANTHROPIC_API_KEY:
        return None
    payload = {
        "model": ANTHROPIC_MODEL,
        "max_tokens": 1400,
        "temperature": 0.25,
        "system": system_prompt,
        "messages": [{"role": "user", "content": [{"type": "text", "text": user_prompt}]}],
    }
    try:
        async with httpx.AsyncClient(timeout=50.0) as client:
            response = await client.post(
                "https://api.anthropic.com/v1/messages",
                headers={
                    "x-api-key": ANTHROPIC_API_KEY,
                    "anthropic-version": "2023-06-01",
                    "content-type": "application/json",
                },
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
    except httpx.HTTPError:
        return None

    content_blocks = data.get("content", [])
    texts = [block.get("text", "").strip() for block in content_blocks if block.get("type") == "text"]
    final_text = "\n\n".join(filter(None, texts)).strip()
    return final_text or None


def build_ai_context(kind: str, issue_text: str, language: str, analysis: dict[str, Any]) -> tuple[str, str]:
    matched = "\n".join(
        f"- {item['citation']}: {item['title']} | {item['snippet']}" for item in analysis.get("matched_laws", [])[:5]
    )
    rights = analysis.get("rights_awareness", {})
    rights_text = "\n".join(f"- {item}" for item in rights.get("rights", [])[:4])
    plan_text = "\n".join(
        f"{step['step']}. {step['title']}: {'; '.join(step['items'][:2])}"
        for step in analysis.get("step_by_step_action_plan", [])[:4]
    )

    system_prompt = (
        "You are Public Defender AI for India. Provide legal guidance, not legal advice. "
        "Use simple, calm, non-judgmental language understandable to a class 10 student. "
        "Always say the answer is not a substitute for a lawyer. "
        f"Respond in {LANGUAGE_META[language]['label']} when possible."
    )

    if kind == "chat":
        user_prompt = (
            f"User issue: {issue_text}\n\n"
            "Use this grounded context:\n"
            f"Problem summary: {analysis['problem_summary']['plain_summary']}\n"
            f"Why it matters: {analysis['legal_understanding']['why_it_matters_legally']}\n"
            f"Action plan:\n{plan_text}\n"
            f"Rights:\n{rights_text}\n"
            f"Relevant legal references:\n{matched}\n\n"
            "Reply with the format:\n"
            "1. Problem Summary\n2. Legal Understanding\n3. Step-by-Step Action Plan\n4. Insights\n5. Smart Suggestions\n6. Short disclaimer\n"
            "Be practical. Do not invent case law or statutes outside the context above."
        )
    elif kind == "analysis":
        user_prompt = (
            f"Create a concise companion explanation for this issue: {issue_text}\n\n"
            f"Problem summary: {analysis['problem_summary']['plain_summary']}\n"
            f"Matched laws:\n{matched}\n"
            f"Action plan:\n{plan_text}\n"
            f"Insights score: {analysis['insights']['case_strength_score']}/100\n"
            "Write 5 short sections with simple language and no legal jargon overload."
        )
    elif kind == "document":
        user_prompt = (
            "Polish the following legal-information draft into cleaner formal language without adding false facts. "
            "Preserve placeholders.\n\n"
            f"{issue_text}"
        )
    else:
        user_prompt = (
            f"Create a short roleplay coaching note for this situation: {issue_text}\n"
            f"Action plan:\n{plan_text}\n"
            "Keep it calm, practical, and short."
        )
    return system_prompt, user_prompt


app = FastAPI(
    title="Public Defender AI",
    description="Indian legal guidance assistant powered by FastAPI and local law corpora.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/api/health")
async def health() -> dict[str, Any]:
    try:
        corpus = get_corpus()
        return {
            "status": "ok",
            "ai_enabled": bool(ANTHROPIC_API_KEY),
            "model": ANTHROPIC_MODEL if ANTHROPIC_API_KEY else None,
            "counts": corpus.counts(),
            "languages": list(LANGUAGE_META.keys()),
            "rights_categories": list(RIGHTS_LIBRARY.keys()),
        }
    except Exception as exc:
        return {
            "status": "error",
            "ai_enabled": bool(ANTHROPIC_API_KEY),
            "model": ANTHROPIC_MODEL if ANTHROPIC_API_KEY else None,
            "counts": None,
            "languages": list(LANGUAGE_META.keys()),
            "rights_categories": list(RIGHTS_LIBRARY.keys()),
            "corpus_error": repr(exc),
        }


@app.get("/api/search")
async def search_law(
    query: str = Query(..., min_length=2),
    source: str | None = Query(default=None),
    limit: int = Query(default=8, ge=1, le=20),
) -> dict[str, Any]:
    corpus = get_corpus()
    if source and source not in SOURCE_LABELS:
        raise HTTPException(status_code=400, detail="Unsupported source")
    results = corpus.search(query, source=source, limit=limit)
    return {"query": query, "results": results, "count": len(results)}


@app.get("/api/rights/{category}")
async def rights_lookup(category: str, language: str = Query(default="english")) -> dict[str, Any]:
    return build_rights_bundle(category, normalise_language(language))


@app.post("/api/analyze")
async def analyze_case(payload: AnalyzeRequest) -> dict[str, Any]:
    language = normalise_language(payload.preferred_language)
    analysis = build_case_analysis(
        issue_text=payload.issue,
        location=payload.location,
        urgency=payload.urgency,
        documents=payload.documents,
        language=language,
        extra_details=payload.extra_details,
    )
    system_prompt, user_prompt = build_ai_context("analysis", payload.issue, language, analysis)
    analysis["ai_companion"] = await call_anthropic(system_prompt, user_prompt)
    analysis["ai_mode"] = "anthropic" if analysis["ai_companion"] else "local"
    return analysis


@app.post("/api/generate-document")
async def generate_document(payload: DocumentRequest) -> dict[str, Any]:
    language = normalise_language(payload.preferred_language)
    category = infer_category(" ".join([payload.issue, payload.facts]))
    body = generate_document_text(payload, category)
    analysis = build_case_analysis(
        issue_text=payload.issue,
        location=payload.location,
        urgency=payload.urgency,
        documents=payload.documents,
        language=language,
        extra_details=payload.facts,
    )
    system_prompt, user_prompt = build_ai_context("document", body, language, analysis)
    polished = await call_anthropic(system_prompt, user_prompt)
    return {
        "document_type": payload.document_type,
        "title": build_document_title(payload.document_type),
        "draft": polished or body,
        "base_draft": body,
        "recommended_next_steps": analysis["step_by_step_action_plan"][:3],
        "language": language,
        "disclaimer": LANGUAGE_META[language]["disclaimer"],
        "ai_mode": "anthropic" if polished else "local",
    }


@app.post("/api/simulate-conversation")
async def simulate_conversation(payload: ConversationRequest) -> dict[str, Any]:
    language = normalise_language(payload.preferred_language)
    category = infer_category(payload.issue)
    analysis = build_case_analysis(
        issue_text=payload.issue,
        location=payload.location,
        urgency=payload.urgency,
        documents=payload.documents,
        language=language,
    )
    script = build_conversation_script(payload, category)
    system_prompt, user_prompt = build_ai_context("conversation", payload.issue, language, analysis)
    coach_note = await call_anthropic(system_prompt, user_prompt)
    return {
        "scenario": payload.counterpart,
        "goal": payload.goal,
        "tone": payload.tone,
        "script": script,
        "coach_note": coach_note,
        "tips": analysis["dos_and_donts"]["dos"],
        "disclaimer": LANGUAGE_META[language]["disclaimer"],
        "ai_mode": "anthropic" if coach_note else "local",
    }


@app.post("/api/chat")
async def chat(payload: ChatRequest) -> dict[str, Any]:
    language = normalise_language(payload.preferred_language)
    issue_seed = payload.issue or payload.message
    analysis = build_case_analysis(
        issue_text=issue_seed,
        location=payload.location,
        urgency=payload.urgency,
        documents=payload.documents,
        language=language,
    )
    system_prompt, user_prompt = build_ai_context("chat", payload.message, language, analysis)
    ai_reply = await call_anthropic(system_prompt, user_prompt)
    return {
        "reply": ai_reply or format_chat_response(payload.message, analysis, language),
        "citations": analysis["matched_laws"],
        "language": language,
        "mode": "anthropic" if ai_reply else "local",
        "disclaimer": LANGUAGE_META[language]["disclaimer"],
    }


@app.get("/", include_in_schema=False)
async def serve_frontend() -> FileResponse:
    return FileResponse(TEMPLATE_FILE)


@app.get("/{full_path:path}", include_in_schema=False)
async def serve_spa(full_path: str) -> FileResponse:
    if full_path == "api" or full_path == "static" or full_path.startswith("api/") or full_path.startswith("static/"):
        raise HTTPException(status_code=404, detail="Not found")
    return FileResponse(TEMPLATE_FILE)
