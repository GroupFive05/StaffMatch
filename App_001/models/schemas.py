from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum


class Categoria(str, Enum):
    funzionale = "Funzionale"
    tecnica = "Tecnica"

class Stato(str, Enum):
    new = "New"
    active = "Active"
    closed = "Closed"

class StatoMatch(str, Enum):
    proposed = "Proposed"
    confirmed = "Confirmed"
    rejected = "Rejected"

class StatoRichiesta(str, Enum):
    open = "Open"
    matched = "Matched"
    confirmed = "Confirmed"


class Skill(BaseModel):
    id: str
    nome: str
    categoria: Categoria
    descrizione: str

class Ruolo(BaseModel):
    id: str
    nome: str
    seniority: str
    descrizione: str
    costo_orario: float

class GruppoRuolo(BaseModel):
    id: str
    nome: str
    descrizione: str
    ruoli_ids: list[str]

class ResourceSkill(BaseModel):
    skill_id: str
    livello: int  # 1-5

class Risorsa(BaseModel):
    id: str
    nome: str
    cognome: str
    email: EmailStr
    data_nascita: str
    ruolo_id: str
    costo_orario: float
    skill_ids: list[ResourceSkill]
    lingue: list[str]
    is_active: bool
    gruppo_ruolo_ids: list[str]

class RisorsaCreate(BaseModel):
    nome: str
    cognome: str
    email: EmailStr
    data_nascita: str
    ruolo_id: str
    costo_orario: Optional[float] = None
    skill_ids: list[ResourceSkill] = []
    lingue: list[str] = []
    gruppo_ruolo_ids: list[str] = ["GR001"]

class ReferenteCliente(BaseModel):
    nome: str
    cognome: str

class Progetto(BaseModel):
    id: str
    nome: str
    cliente: str
    referente_it_cliente: ReferenteCliente
    manager_id: str
    skill_principale_id: str
    skill_secondarie_ids: list[str]
    data_inizio: str
    data_fine_prevista: str
    stato: Stato
    descrizione: str

class ProgettoCreate(BaseModel):
    nome: str
    cliente: str
    referente_it_cliente: ReferenteCliente
    manager_id: str
    skill_principale_id: str
    skill_secondarie_ids: list[str] = []
    data_inizio: str
    data_fine_prevista: str
    descrizione: str = ""

class SkillRichiesta(BaseModel):
    skill_id: str
    livello_minimo: int

class SlotRisorsa(BaseModel):
    mansione_id: str
    percentuale_allocazione: int  # 10–100

class Opportunity(BaseModel):
    id: str
    titolo: str
    cliente: str
    referente_it_cliente: ReferenteCliente
    manager_id: str
    skill_richieste: list[SkillRichiesta]
    slot_risorse: list[SlotRisorsa]
    data_inizio: str
    data_fine_prevista: str
    stato: Stato
    descrizione: str

class OpportunityCreate(BaseModel):
    titolo: str
    cliente: str
    referente_it_cliente: ReferenteCliente
    manager_id: str
    skill_richieste: list[SkillRichiesta]
    slot_risorse: list[SlotRisorsa]
    data_inizio: str
    data_fine_prevista: str
    descrizione: str = ""

class OpportunityUpdate(BaseModel):
    titolo: Optional[str] = None
    cliente: Optional[str] = None
    data_inizio: Optional[str] = None
    data_fine_prevista: Optional[str] = None
    descrizione: Optional[str] = None
    skill_richieste: Optional[list[SkillRichiesta]] = None
    slot_risorse: Optional[list[SlotRisorsa]] = None

class ProgettoUpdate(BaseModel):
    nome: Optional[str] = None
    cliente: Optional[str] = None
    data_fine_prevista: Optional[str] = None
    descrizione: Optional[str] = None

class AllocazioneCreate(BaseModel):
    risorsa_id: str
    percentuale: int
    data_inizio: str
    data_fine: str
    ruolo_nel_progetto: str = "Consultant"

class Allocazione(BaseModel):
    id: str
    risorsa_id: str
    progetto_id: str
    percentuale: int
    data_inizio: str
    data_fine: str
    ruolo_nel_progetto: str

class MatchResult(BaseModel):
    id: str
    opportunity_id: str
    risorsa_id: str
    score: int
    motivazione: str
    stato: StatoMatch

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    nome: str
    cognome: str
    gruppi: list[str]
    must_change_password: bool = False

class ChangePasswordRequest(BaseModel):
    password_attuale: str
    nuova_password: str
class RisorsaACN(BaseModel):
    id: str
    level: Optional[int] = None
    anni_esperienza: Optional[int] = None
    disponibilita: Optional[int] = None
    available_from: Optional[str] = None
    is_stagista: bool = False

class CertCatalog(BaseModel):
    cert_id: str
    nome_cert: Optional[str] = None
    vendor: Optional[str] = None
    categoria: Optional[str] = None

class Contract(BaseModel):
    contract_id: str
    contract_title: Optional[str] = None
    client_name: Optional[str] = None
    industry_sector: Optional[str] = None
    country: Optional[str] = None
    contract_manager: Optional[str] = None
    cal: Optional[str] = None
    service_group: Optional[str] = None
    practice_lead: Optional[str] = None
    data_inizio: Optional[str] = None
    data_fine: Optional[str] = None
    contract_revenue: Optional[float] = None
    costi: Optional[float] = None
    contract_status: Optional[str] = None
    is_cross_practice: bool = False
    da_practice_pct: Optional[int] = None
    eid: Optional[int] = None

class Milestone(BaseModel):
    milestone_id: str
    opportunity_id: Optional[str] = None
    po_number: Optional[str] = None
    project_phase: Optional[str] = None
    milestone_description: Optional[str] = None
    billable_amount_eur: Optional[float] = None
    planned_billing_date: Optional[str] = None
    actual_billing_date: Optional[str] = None
    milestone_status: Optional[str] = None
    invoice_number: Optional[str] = None

class OSR(BaseModel):
    osr_id: str
    id: Optional[str] = None
    opportunity_id: Optional[str] = None
    ruolo_in_progetto: Optional[str] = None
    perc_allocazione: Optional[int] = None
    chargeability_pct: Optional[int] = None
    data_inizio: Optional[str] = None
    data_fine: Optional[str] = None
    stato: Optional[str] = None
class ResourceV2Certification(BaseModel):
    cert_id: str
    city: Optional[str] = None
    expiration_date: Optional[str] = None


class ResourceV2Create(BaseModel):
    eid: int
    nome: str
    cognome: str
    email: str
    level: int
    anni_esperienza: int = 0
    is_stagista: bool = False
    hire_date: Optional[str] = None
    people_lead: Optional[str] = None
    city: Optional[str] = None
    previous_experience_years: Optional[int] = None
    skills: list[str] = []
    languages: list[str] = []
    certifications: list[ResourceV2Certification] = []

class MatchingAIRequest(BaseModel):
    opportunity_id: str
    osr_id: Optional[str] = None
    role: str
    start_date: str
    end_date: str
    skills: list[str] = []
    certifications: list[str] = []
    languages: list[str] = []
    city: Optional[str] = None
    min_experience_years: Optional[int] = None
    weights: dict[str, float] = {}

class MatchingAIRequest(BaseModel):
    opportunity_id: str
    osr_id: Optional[str] = None
    role: str
    start_date: str
    end_date: str
    skills: list[str] = []
    certifications: list[str] = []
    languages: list[str] = []
    city: Optional[str] = None
    min_experience_years: Optional[int] = None
    weights: dict[str, float] = {}

class MatchingWeightsSuggestionRequest(BaseModel):
    opportunity: dict
    role: str
    start_date: str
    end_date: str
    skills: list[str] = []
    certifications: list[str] = []
    languages: list[str] = []
    city: Optional[str] = None
    min_experience_years: Optional[int] = None

class ResourceSelectionRationaleRequest(BaseModel):
    candidate: dict
    opportunity: dict
    role: str
    start_date: str
    end_date: str
    osr_id: Optional[str] = None

class ResourceCVSummaryRequest(BaseModel):
    resource: dict


class ContractCreate(BaseModel):
    contract_title: str
    client_name: str
    industry_sector: Optional[str] = None
    country: Optional[str] = None
    service_group: Optional[str] = None
    practice_lead: Optional[str] = None
    manager_eid: Optional[int] = None
    data_inizio: str
    data_fine: str
    contract_revenue: float = 0
    costi: float = 0
    direct_costs: Optional[float] = None
    other_costs: Optional[float] = None
    contract_status: Optional[str] = "Active"


class OpportunityCreate(BaseModel):
    opportunity_title: str
    contract_id: str
    opportunity_stage: Optional[str] = None
    main_tech_cluster: Optional[str] = None
    functional_area: Optional[str] = None
    data_inizio: str
    data_fine: str
    opportunity_value: float = 0
    opportunity_status: Optional[str] = "Pipeline"


class OSRCreate(BaseModel):
    eid: int
    opportunity_id: str
    ruolo_in_progetto: str
    perc_allocazione: int
    chargeability_pct: int = 0
    data_inizio: str
    data_fine: str


class MilestoneCreate(BaseModel):
    opportunity_id: str
    po_number: Optional[str] = None
    project_phase: Optional[str] = None
    description: str
    amount: float
    planned_date: str
    actual_date: Optional[str] = None
    status: Optional[str] = "Planned"
    invoice_number: Optional[str] = None
