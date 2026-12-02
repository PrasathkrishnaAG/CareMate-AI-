const API_BASE = ((import.meta as any).env?.VITE_API_BASE as string) || '/api/v1';

export const getUploadUrl = (path: string) => {
  if (!path) return '';
  if (path.startsWith('http')) return path;
  return path.startsWith('/') ? path : `/${path}`;
};

export interface Patient {
  patientId: number;
  name: string;
  age: number;
  gender: string;
  height?: number;
  weight?: number;
  diabetesInfo?: string;
  caregiverId?: number;
}

export interface DailyScheduleItem {
  medicationId: number;
  name: string;
  dosage: string;
  scheduledTime: string;
  mealTiming: string;
  instructions: string;
  status: 'Pending' | 'Taken' | 'Delayed' | 'Missed';
  recordId?: number;
  responseLatencyMinutes?: number;
}

export interface AdherenceAnalytics {
  patientId: number;
  totalScheduled: number;
  takenCount: number;
  delayedCount: number;
  missedCount: number;
  adherenceRate: number;
  averageDelayMinutes: number;
  consecutiveMisses: number;
  escalationTriggered: boolean;
  statusLabel: string;
}

export interface AdaptiveInsight {
  medicationId: number;
  medicationName: string;
  currentScheduledTime: string;
  suggestedShiftedTime?: string;
  typicalDelayMinutes: number;
  recommendedStrategy: string;
  reasoning: string;
}

export interface DailyGuidance {
  patientId: number;
  date: string;
  healthScore: number;
  overallStatus: string;
  dailyTip: string;
  dietSuggestion: string;
  hydrationTargetML: number;
  footCareTip: string;
  adaptiveInsights: AdaptiveInsight[];
  disclaimer: string;
}

export interface HydrationData {
  hydrationId: number;
  patientId: number;
  date: string;
  waterIntakeML: number;
  targetML: number;
  percentage: number;
  glassesCount: number;
}

export interface ReferenceMatch {
  referenceId: string;
  category: string;
  similarityScore: number;
  description: string;
  clinicalNotes: string;
  urgencyLevel: string;
  recommendedActions: string;
}

export interface WoundScreeningResult {
  screeningId: number;
  patientId: number;
  imagePath: string;
  screeningDate: string;
  predictedClass: string;
  confidenceScore: number;
  urgencyLevel: 'Low' | 'Moderate' | 'High' | 'Critical';
  screeningResult: string;
  notes?: string;
  qualityCheck?: {
    isValid: boolean;
    message: string;
    brightnessScore: number;
    sharpnessScore: number;
  };
  referenceMatches?: ReferenceMatch[];
  clinicalDisclaimer: string;
}

export interface AppointmentItem {
  appointmentId: number;
  patientId: number;
  doctorName: string;
  dateTime: string;
  purpose: string;
  status: string;
  notes?: string;
}

export interface CaregiverAlertItem {
  alertId: number;
  caregiverId: number;
  patientId: number;
  alertType: string;
  severity: string;
  message: string;
  status: string;
  createdAt: string;
}

export interface HealthCampItem {
  campId: number;
  name: string;
  location: string;
  latitude?: number;
  longitude?: number;
  startDate: string;
  endDate: string;
  description: string;
  contact: string;
  organizer: string;
  distanceKm?: number;
  directionsUrl?: string;
  mapsUrl?: string;
  upcomingBadge?: string;
}

export interface MedicationResponse {
  medicationId: number;
  patientId: number;
  name: string;
  dosage: string;
  schedule: string;
  frequency: string;
  mealTiming?: string;
  instructions?: string;
  isActive: boolean;
  createdAt: string;
}

export interface MedicationCreatePayload {
  patientId: number;
  name: string;
  dosage: string;
  schedule: string;
  frequency: string;
  mealTiming?: string;
  instructions?: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  role: string;
  userId: number;
  name: string;
}

export interface PatientRegisterPayload {
  name: string;
  age: number;
  gender: string;
  email: string;
  password: string;
  height?: number;
  weight?: number;
  diabetesInfo?: string;
  caregiverId?: number;
}

export interface CaregiverRegisterPayload {
  name: string;
  email: string;
  password: string;
  relation: string;
  phone: string;
  address?: string;
}

// ── Link request interfaces ───────────────────────────────────────────────────

export interface PatientLinkStatus {
  linked: boolean;
  caregiverId?: number;
  caregiverName?: string;
  caregiverEmail?: string;
  caregiverPhone?: string;
  caregiverRelation?: string;
  pendingRequestId?: number;
  pendingStatus?: string;
}

export interface LinkRequestOut {
  requestId: number;
  patientId: number;
  caregiverId: number;
  status: string;         // "pending" | "approved" | "rejected" | "cancelled"
  initiatedBy?: 'patient' | 'caregiver';
  message?: string;
  createdAt: string;
  respondedAt?: string;
  patientName?: string;
  patientAge?: number;
  caregiverName?: string;
  caregiverEmail?: string;
  caregiverPhone?: string;
  caregiverRelation?: string;
}

export interface CaregiverPatientItem {
  patientId: number;
  name: string;
  age: number;
  gender: string;
  diabetesInfo?: string;
}

// API Functions
export const api = {
  // ── Auth ──────────────────────────────────────────────────────────────────
  login: async (email: string, password: string, role: string): Promise<TokenResponse> => {
    const res = await fetch(`${API_BASE}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password, role }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Login failed' }));
      throw new Error(err.detail || 'Login failed');
    }
    return res.json();
  },

  registerPatient: async (payload: PatientRegisterPayload): Promise<Patient> => {
    const res = await fetch(`${API_BASE}/auth/patients/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Registration failed' }));
      throw new Error(err.detail || 'Registration failed');
    }
    return res.json();
  },

  registerCaregiver: async (payload: CaregiverRegisterPayload): Promise<any> => {
    const res = await fetch(`${API_BASE}/auth/caregivers/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Registration failed' }));
      throw new Error(err.detail || 'Registration failed');
    }
    return res.json();
  },

  // Patients
  getPatients: async (): Promise<Patient[]> => {
    const res = await fetch(`${API_BASE}/auth/patients`);
    return res.json();
  },

  // Today's schedule
  getTodaySchedule: async (patientId: number): Promise<DailyScheduleItem[]> => {
    const res = await fetch(`${API_BASE}/medications/patient/${patientId}/today-schedule`);
    return res.json();
  },

  // Adherence
  logAdherence: async (payload: {
    patientId: number;
    medicationId: number;
    response: 'Taken' | 'Delayed' | 'Missed';
    latencyMinutes?: number;
    notes?: string;
  }) => {
    const res = await fetch(`${API_BASE}/adherence/log`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    return res.json();
  },

  getAnalytics: async (patientId: number): Promise<AdherenceAnalytics> => {
    const res = await fetch(`${API_BASE}/adherence/patient/${patientId}/analytics`);
    return res.json();
  },

  // Adaptive & Guidance
  getDailyGuidance: async (patientId: number): Promise<DailyGuidance> => {
    const res = await fetch(`${API_BASE}/adaptive/patient/${patientId}/daily-guidance`);
    return res.json();
  },

  getReminderInsights: async (patientId: number): Promise<AdaptiveInsight[]> => {
    const res = await fetch(`${API_BASE}/adaptive/patient/${patientId}/reminder-insights`);
    return res.json();
  },

  // Hydration
  getHydration: async (patientId: number): Promise<HydrationData> => {
    const res = await fetch(`${API_BASE}/hydration/patient/${patientId}/today`);
    return res.json();
  },

  logWater: async (patientId: number, amountML = 250): Promise<HydrationData> => {
    const res = await fetch(`${API_BASE}/hydration/log`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ patientId, amountML })
    });
    return res.json();
  },

  // Appointments
  getAppointments: async (patientId: number): Promise<AppointmentItem[]> => {
    const res = await fetch(`${API_BASE}/appointments/patient/${patientId}`);
    return res.json();
  },

  createAppointment: async (payload: {
    patientId: number;
    doctorName: string;
    dateTime: string;
    purpose: string;
    notes?: string;
  }): Promise<AppointmentItem> => {
    const res = await fetch(`${API_BASE}/appointments/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Failed to create appointment' }));
      throw new Error(err.detail || 'Failed to create appointment');
    }
    return res.json();
  },

  // Wound Screening
  uploadWoundImage: async (patientId: number, file: File, notes?: string): Promise<WoundScreeningResult> => {
    const formData = new FormData();
    formData.append('patientId', patientId.toString());
    formData.append('file', file);
    if (notes) formData.append('notes', notes);

    const res = await fetch(`${API_BASE}/wound/screen`, {
      method: 'POST',
      body: formData
    });
    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || 'Screening failed');
    }
    return res.json();
  },

  getWoundHistory: async (patientId: number): Promise<WoundScreeningResult[]> => {
    const res = await fetch(`${API_BASE}/wound/patient/${patientId}/history`);
    return res.json();
  },

  // Caregiver
  getCaregiverAlerts: async (caregiverId: number): Promise<CaregiverAlertItem[]> => {
    const res = await fetch(`${API_BASE}/caregiver/${caregiverId}/alerts`);
    return res.json();
  },

  acknowledgeAlert: async (alertId: number) => {
    const res = await fetch(`${API_BASE}/caregiver/alerts/${alertId}/status`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ status: 'Acknowledged' })
    });
    return res.json();
  },

  // Health Camps
  getHealthCamps: async (lat = 12.9716, lon = 79.1588): Promise<HealthCampItem[]> => {
    const res = await fetch(`${API_BASE}/health-camps/?lat=${lat}&lon=${lon}`);
    return res.json();
  },

  // ── Patient Medications (read) ────────────────────────────────────────────
  getPatientMedications: async (patientId: number): Promise<MedicationResponse[]> => {
    const res = await fetch(`${API_BASE}/medications/patient/${patientId}`);
    return res.json();
  },

  // ── Caregiver Medication Management ──────────────────────────────────────
  caregiverAddMedication: async (
    caregiverId: number,
    patientId: number,
    payload: MedicationCreatePayload
  ): Promise<MedicationResponse> => {
    const res = await fetch(
      `${API_BASE}/caregiver/${caregiverId}/patients/${patientId}/medications`,
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      }
    );
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Failed to add medication' }));
      throw new Error(err.detail || 'Failed to add medication');
    }
    return res.json();
  },

  caregiverUpdateMedication: async (
    caregiverId: number,
    medicationId: number,
    payload: MedicationCreatePayload
  ): Promise<MedicationResponse> => {
    const res = await fetch(
      `${API_BASE}/caregiver/${caregiverId}/medications/${medicationId}`,
      {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      }
    );
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Failed to update' }));
      throw new Error(err.detail || 'Failed to update medication');
    }
    return res.json();
  },

  caregiverDeleteMedication: async (caregiverId: number, medicationId: number): Promise<void> => {
    const res = await fetch(
      `${API_BASE}/caregiver/${caregiverId}/medications/${medicationId}`,
      { method: 'DELETE' }
    );
    if (!res.ok) throw new Error('Failed to deactivate medication');
  },

  // ── Patient Notifications ─────────────────────────────────────────────────
  getPatientNotifications: async (patientId: number): Promise<CaregiverAlertItem[]> => {
    const res = await fetch(`${API_BASE}/caregiver/patient/${patientId}/notifications`);
    if (!res.ok) return [];
    return res.json();
  },

  // ── Patient↔Caregiver Link Requests ──────────────────────────────────────
  getPatientLinkStatus: async (patientId: number): Promise<PatientLinkStatus> => {
    const res = await fetch(`${API_BASE}/link/patient/${patientId}`);
    if (!res.ok) throw new Error('Failed to fetch link status');
    return res.json();
  },

  sendLinkRequest: async (
    patientId: number,
    caregiverEmail: string,
    message?: string
  ): Promise<LinkRequestOut> => {
    const res = await fetch(`${API_BASE}/link/request`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ patientId, caregiverEmail, message }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Failed to send request' }));
      throw new Error(err.detail || 'Failed to send request');
    }
    return res.json();
  },

  cancelLink: async (patientId: number): Promise<void> => {
    const res = await fetch(`${API_BASE}/link/patient/${patientId}`, { method: 'DELETE' });
    if (!res.ok) throw new Error('Failed to cancel/unlink');
  },

  getCaregiverLinkRequests: async (caregiverId: number): Promise<LinkRequestOut[]> => {
    const res = await fetch(`${API_BASE}/link/caregiver/${caregiverId}/requests`);
    if (!res.ok) return [];
    return res.json();
  },

  respondToLinkRequest: async (
    requestId: number,
    action: 'approved' | 'rejected'
  ): Promise<LinkRequestOut> => {
    const res = await fetch(`${API_BASE}/link/requests/${requestId}/respond`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Failed to respond' }));
      throw new Error(err.detail || 'Failed to respond');
    }
    return res.json();
  },

  sendLinkRequestById: async (
    patientId: number,
    caregiverId: number,
    message?: string
  ): Promise<LinkRequestOut> => {
    const res = await fetch(`${API_BASE}/link/request-by-id`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ patientId, caregiverId, message }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Failed to send request' }));
      throw new Error(err.detail || 'Failed to send request');
    }
    return res.json();
  },

  caregiverSendLinkRequestById: async (
    caregiverId: number,
    patientId: number,
    message?: string
  ): Promise<LinkRequestOut> => {
    const res = await fetch(`${API_BASE}/link/caregiver-request-by-id`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ caregiverId, patientId, message }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Failed to send request' }));
      throw new Error(err.detail || 'Failed to send request');
    }
    return res.json();
  },

  getPatientIncomingRequests: async (patientId: number): Promise<LinkRequestOut[]> => {
    const res = await fetch(`${API_BASE}/link/patient/${patientId}/incoming-requests`);
    if (!res.ok) return [];
    return res.json();
  },

  patientRespondToLinkRequest: async (
    requestId: number,
    action: 'approved' | 'rejected'
  ): Promise<LinkRequestOut> => {
    const res = await fetch(`${API_BASE}/link/patient-requests/${requestId}/respond`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: 'Failed to respond' }));
      throw new Error(err.detail || 'Failed to respond');
    }
    return res.json();
  },

  getCaregiverPatients: async (caregiverId: number): Promise<CaregiverPatientItem[]> => {
    const res = await fetch(`${API_BASE}/caregiver/${caregiverId}/patients`);
    if (!res.ok) return [];
    return res.json();
  },
};
