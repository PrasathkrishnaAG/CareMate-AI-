from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel

class AdaptiveReminderInsight(BaseModel):
    medicationId: int
    medicationName: str
    currentScheduledTime: str
    suggestedShiftedTime: Optional[str]
    typicalDelayMinutes: int
    recommendedStrategy: str             # e.g., "Shift 30 mins after breakfast", "Add persistent audio chime"
    reasoning: str

class DailyGuidanceResponse(BaseModel):
    patientId: int
    date: str
    healthScore: int                     # e.g., 85/100
    overallStatus: str                   # "Good Adherence", "Attention Needed"
    dailyTip: str
    dietSuggestion: str
    hydrationTargetML: int
    footCareTip: str
    adaptiveInsights: List[AdaptiveReminderInsight]
    disclaimer: str = "AI-generated preventive health guidance. Not a substitute for physician advice."
    dayOfWeek: Optional[str] = None
    timeOfDay: Optional[str] = None
    daySubtitle: Optional[str] = None

class PreventiveAdvice(BaseModel):
    title: str
    category: str
    content: str
    reason: str
    urgency: str
