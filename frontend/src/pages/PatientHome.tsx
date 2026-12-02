import React, { useState } from 'react';
import { 
  Pill, 
  Volume2, 
  CheckCircle2, 
  Clock, 
  XCircle, 
  Droplets, 
  Sparkles, 
  Utensils, 
  ShieldCheck, 
  AlertCircle,
  Bell
} from 'lucide-react';
import { DailyScheduleItem, DailyGuidance, HydrationData, MedicationResponse, api } from '../services/api';
import { speakText } from '../utils/speech';
import { ConnectCaregiver } from '../components/ConnectCaregiver';

interface PatientHomeProps {
  patientId: number;
  schedule: DailyScheduleItem[];
  guidance: DailyGuidance | null;
  hydration: HydrationData | null;
  onRefresh: () => void;
  caregiverId?: number;
  onLinkChanged?: () => void;
}

export const PatientHome: React.FC<PatientHomeProps> = ({
  patientId,
  schedule,
  guidance,
  hydration,
  onRefresh,
  caregiverId,
  onLinkChanged,
}) => {
  const [loadingAction, setLoadingAction] = useState<number | null>(null);
  const [waterLoading, setWaterLoading] = useState(false);
  const [allMeds, setAllMeds] = useState<MedicationResponse[]>([]);
  const [medView, setMedView] = useState<'today' | 'all'>('today');
  const [notifPermission, setNotifPermission] = useState<string>(
    typeof Notification !== 'undefined' ? Notification.permission : 'default'
  );

  const loadAllMeds = React.useCallback(async () => {
    try {
      const data = await api.getPatientMedications(patientId);
      setAllMeds(data);
    } catch {}
  }, [patientId]);

  React.useEffect(() => {
    loadAllMeds();
  }, [loadAllMeds]);

  const requestNotificationAccess = async () => {
    if (typeof Notification !== 'undefined') {
      try {
        const perm = await Notification.requestPermission();
        setNotifPermission(perm);
        if (perm === 'granted') {
          new Notification("CareMate AI Reminders Active", {
            body: "You will receive notifications whenever a diabetes dose is scheduled.",
          });
          speakText("Medication reminders are now active on your device.");
        }
      } catch (e) {}
    }
  };

  // Find next pending or due dose
  const pendingDoses = schedule.filter(item => !item.status || item.status === 'Pending' || item.status === 'Delayed');
  const activeDueDose = pendingDoses.length > 0 ? pendingDoses[0] : null;

  const handleAction = async (
    medicationId: number, 
    response: 'Taken' | 'Delayed' | 'Missed',
    latencyMinutes = 0
  ) => {
    setLoadingAction(medicationId);
    try {
      if (response === 'Taken') {
        speakText("Medicine marked as taken.");
      } else if (response === 'Missed') {
        speakText("Medicine marked as not taken.");
      } else if (response === 'Delayed') {
        speakText("Reminder delayed by 30 minutes.");
      }

      await api.logAdherence({
        patientId,
        medicationId,
        response,
        latencyMinutes,
        notes: response === 'Delayed' ? 'Logged 30m delay by patient' : (response === 'Missed' ? 'Marked as Not Taken by patient' : 'Confirmed Taken')
      });
      onRefresh();
    } catch (e) {
      console.error("Adherence log error", e);
      alert("Failed to update medication status. Please try again.");
    } finally {
      setLoadingAction(null);
    }
  };

  const handleDrinkWater = async () => {
    setWaterLoading(true);
    try {
      await api.logWater(patientId, 250);
      speakText("Water logged. Stay well hydrated!");
      onRefresh();
    } catch (e) {
      alert("Failed to update water intake.");
    } finally {
      setWaterLoading(false);
    }
  };

  return (
    <div className="space-y-6 pb-20">
      {/* 1. AI Daily Guidance Card */}
      {guidance && (
        <section className="bg-gradient-to-br from-emerald-700 to-teal-900 text-white p-6 rounded-3xl shadow-lg relative overflow-hidden">
          <div className="flex items-start justify-between gap-3">
            <div className="flex items-center gap-2">
              <Sparkles className="w-6 h-6 text-emerald-300" />
              <span className="text-xs font-bold uppercase tracking-widest text-emerald-200">
                Gemini Health Intelligence
              </span>
            </div>
            <button
              onClick={() => speakText(`${guidance.dailyTip}. Diet advice: ${guidance.dietSuggestion}`)}
              className="bg-emerald-600/60 hover:bg-emerald-600 px-3 py-1.5 rounded-xl text-xs font-bold flex items-center gap-1.5 border border-emerald-400/30 transition-all shadow-sm"
              title="Listen to daily guidance"
            >
              <Volume2 className="w-4 h-4" /> Listen
            </button>
          </div>

          <h2 className="text-xl sm:text-2xl font-black mt-3 leading-snug">
            {guidance.dailyTip}
          </h2>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 mt-4 pt-4 border-t border-emerald-600/50 text-sm">
            <div className="flex items-start gap-2.5 bg-emerald-800/40 p-3 rounded-2xl border border-emerald-500/20">
              <Utensils className="w-5 h-5 text-emerald-300 shrink-0 mt-0.5" />
              <div>
                <strong className="block font-bold text-emerald-200 text-xs uppercase">Diet Focus</strong>
                <span className="text-slate-100">{guidance.dietSuggestion}</span>
              </div>
            </div>
            <div className="flex items-start gap-2.5 bg-emerald-800/40 p-3 rounded-2xl border border-emerald-500/20">
              <ShieldCheck className="w-5 h-5 text-emerald-300 shrink-0 mt-0.5" />
              <div>
                <strong className="block font-bold text-emerald-200 text-xs uppercase">Foot Care Rule</strong>
                <span className="text-slate-100">{guidance.footCareTip}</span>
              </div>
            </div>
          </div>

          {/* Adaptive Insight Callout */}
          {guidance.adaptiveInsights && guidance.adaptiveInsights.length > 0 && (
            <div className="mt-4 bg-amber-500/20 border border-amber-300/40 p-3 rounded-2xl text-amber-100 text-xs flex items-center gap-2">
              <AlertCircle className="w-5 h-5 text-amber-300 shrink-0" />
              <span>
                <strong>Adaptive AI Schedule:</strong> {guidance.adaptiveInsights[0].recommendedStrategy}
              </span>
            </div>
          )}
        </section>
      )}

      {/* Browser Notification Access Banner */}
      {typeof window !== 'undefined' && notifPermission !== 'granted' && (
        <div className="bg-blue-50 border-2 border-blue-200 p-4 rounded-3xl flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-sm">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-2xl bg-blue-600 text-white flex items-center justify-center shrink-0 shadow-sm">
              <Bell className="w-5 h-5" />
            </div>
            <div>
              <p className="font-bold text-slate-900 text-sm">Enable Medication Audio & Browser Reminders</p>
              <p className="text-xs text-slate-500 font-medium">Receive real-time alerts when it is time to consume your diabetes pills.</p>
            </div>
          </div>
          <button
            onClick={requestNotificationAccess}
            className="bg-blue-600 hover:bg-blue-700 active:scale-98 text-white font-bold text-xs px-4 py-2.5 rounded-xl shrink-0 transition-all shadow-sm"
          >
            Enable Reminders
          </button>
        </div>
      )}

      {/* Active Due Dose Reminder Box */}
      {activeDueDose && (
        <section className="bg-gradient-to-r from-amber-500 via-orange-500 to-amber-600 text-white p-6 rounded-3xl shadow-lg space-y-4">
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <div className="flex items-center gap-2">
              <span className="relative flex h-3 w-3">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-white opacity-75"></span>
                <span className="relative inline-flex rounded-full h-3 w-3 bg-white"></span>
              </span>
              <span className="text-xs font-black uppercase tracking-widest bg-white/25 px-2.5 py-1 rounded-xl">
                Active Dose Reminder
              </span>
            </div>
            <span className="text-xs font-black bg-black/20 px-3 py-1 rounded-xl">
              Scheduled: {activeDueDose.scheduledTime}
            </span>
          </div>

          <div className="bg-white/15 backdrop-blur-sm p-4 rounded-2xl border border-white/20">
            <div className="flex items-center justify-between gap-3">
              <div>
                <h3 className="text-2xl font-black">{activeDueDose.name}</h3>
                <p className="text-sm font-bold text-amber-100 mt-0.5">
                  {activeDueDose.dosage} · {activeDueDose.mealTiming}
                </p>
                <p className="text-xs text-amber-100 mt-1 italic">{activeDueDose.instructions}</p>
              </div>
              <button
                onClick={() => speakText(`Reminder for ${activeDueDose.name}, ${activeDueDose.dosage}. ${activeDueDose.instructions}`)}
                className="p-3 rounded-2xl bg-white/20 hover:bg-white/30 text-white shrink-0 transition-all"
                title="Listen to medicine instructions"
              >
                <Volume2 className="w-5 h-5" />
              </button>
            </div>
          </div>

          <div className="flex flex-col sm:flex-row gap-2">
            <button
              onClick={() => handleAction(activeDueDose.medicationId, 'Taken')}
              disabled={loadingAction === activeDueDose.medicationId}
              className="flex-1 py-3.5 bg-white hover:bg-emerald-50 active:scale-98 text-emerald-800 font-black rounded-2xl text-sm transition-all shadow flex items-center justify-center gap-2 cursor-pointer"
            >
              <CheckCircle2 className="w-5 h-5 text-emerald-600" />
              I Have Taken This Dose
            </button>
            <button
              onClick={() => handleAction(activeDueDose.medicationId, 'Missed')}
              disabled={loadingAction === activeDueDose.medicationId}
              className="px-4 py-3.5 bg-red-900/50 hover:bg-red-900 active:scale-98 text-white font-black rounded-2xl text-xs transition-all border border-red-300/30 flex items-center justify-center gap-1.5 cursor-pointer"
              title="Alerts caretaker immediately"
            >
              <XCircle className="w-4 h-4" />
              Not Taken
            </button>
            <button
              onClick={() => handleAction(activeDueDose.medicationId, 'Delayed', 30)}
              disabled={loadingAction === activeDueDose.medicationId}
              className="px-4 py-3.5 bg-amber-800/40 hover:bg-amber-800 active:scale-98 text-white font-bold rounded-2xl text-xs transition-all border border-white/20 flex items-center justify-center gap-1.5 cursor-pointer"
            >
              <Clock className="w-4 h-4" /> Delay 30m
            </button>
          </div>
        </section>
      )}

      {/* 2. Today's Medications List vs Full Doctor Prescription List */}
      <section className="space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-200 pb-3">
          <div>
            <h2 className="text-2xl font-black text-slate-900 tracking-tight flex items-center gap-2">
              <Pill className="w-7 h-7 text-emerald-600" />
              {medView === 'today' ? "Today's Prescribed Schedule" : "Doctor's Full Prescription List"}
            </h2>
            <p className="text-xs sm:text-sm font-semibold text-slate-500">
              {medView === 'today'
                ? "Tap the green button as soon as you swallow each dose."
                : "All diabetes medications prescribed by your doctor and entered by your caretaker."}
            </p>
          </div>

          <div className="flex bg-slate-200/85 p-1 rounded-2xl shrink-0 text-xs font-bold shadow-inner self-start sm:self-auto">
            <button
              onClick={() => setMedView('today')}
              className={`px-3.5 py-2 rounded-xl transition-all ${
                medView === 'today' ? 'bg-white text-emerald-800 shadow-sm font-black' : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              ⏰ Today's Doses ({schedule.length})
            </button>
            <button
              onClick={() => setMedView('all')}
              className={`px-3.5 py-2 rounded-xl transition-all ${
                medView === 'all' ? 'bg-white text-emerald-800 shadow-sm font-black' : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              📋 Doctor's Medicine List ({allMeds.length})
            </button>
          </div>
        </div>

        {medView === 'today' ? (
          <div className="space-y-3">
          {schedule.map((item) => {
            const isTaken = item.status === 'Taken';
            const isDelayed = item.status === 'Delayed';
            const isMissed = item.status === 'Missed';
            const isLoading = loadingAction === item.medicationId;

            return (
              <div
                key={`${item.medicationId}-${item.scheduledTime}`}
                className={`p-5 rounded-3xl border-2 transition-all shadow-sm ${
                  isTaken
                    ? 'bg-emerald-50/70 border-emerald-300'
                    : isMissed
                    ? 'bg-red-50/70 border-red-200'
                    : isDelayed
                    ? 'bg-amber-50/70 border-amber-300'
                    : 'bg-white border-slate-200 hover:border-slate-300'
                }`}
              >
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                  {/* Pill Details */}
                  <div className="flex items-start gap-4">
                    <div
                      className={`w-14 h-14 rounded-2xl flex items-center justify-center font-bold text-lg shrink-0 ${
                        isTaken
                          ? 'bg-emerald-600 text-white'
                          : isMissed
                          ? 'bg-red-600 text-white'
                          : isDelayed
                          ? 'bg-amber-500 text-white'
                          : 'bg-slate-100 text-slate-700 border border-slate-200'
                      }`}
                    >
                      {item.scheduledTime}
                    </div>
                    <div>
                      <div className="flex items-center gap-2 flex-wrap">
                        <h3 className="text-xl font-black text-slate-900">{item.name}</h3>
                        <span className="text-xs font-bold px-2 py-0.5 rounded-lg bg-slate-200 text-slate-800">
                          {item.dosage}
                        </span>
                        <span className="text-xs font-semibold px-2 py-0.5 rounded-lg bg-blue-100 text-blue-800">
                          {item.mealTiming}
                        </span>
                      </div>
                      <p className="text-sm font-medium text-slate-600 mt-1">
                        {item.instructions}
                      </p>
                    </div>
                  </div>

                  {/* Actions & Status Buttons */}
                  <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2 justify-end w-full sm:w-auto">
                    {/* Status Badge if already logged */}
                    {isTaken && (
                      <span className="text-xs font-bold text-emerald-800 bg-emerald-100 px-3 py-1 rounded-xl self-start sm:self-auto flex items-center gap-1">
                        <CheckCircle2 className="w-3.5 h-3.5" /> Taken Today
                      </span>
                    )}
                    {isMissed && (
                      <span className="text-xs font-bold text-red-800 bg-red-100 px-3 py-1 rounded-xl self-start sm:self-auto flex items-center gap-1">
                        <XCircle className="w-3.5 h-3.5" /> Not Taken
                      </span>
                    )}
                    {isDelayed && (
                      <span className="text-xs font-bold text-amber-800 bg-amber-100 px-3 py-1 rounded-xl self-start sm:self-auto flex items-center gap-1">
                        <Clock className="w-3.5 h-3.5" /> Delayed 30m
                      </span>
                    )}

                    <div className="flex items-center gap-2 flex-wrap">
                      {/* Taken Button */}
                      <button
                        disabled={isLoading}
                        onClick={() => handleAction(item.medicationId, 'Taken')}
                        className={`flex-1 sm:flex-initial px-5 py-2.5 rounded-2xl font-black text-sm flex items-center justify-center gap-2 transition-all shadow-sm active:scale-95 ${
                          isTaken
                            ? 'bg-emerald-700 text-white ring-2 ring-emerald-500 shadow-md'
                            : 'bg-emerald-600 hover:bg-emerald-700 text-white'
                        }`}
                        title="Mark dose as Taken"
                      >
                        <CheckCircle2 className="w-4 h-4" />
                        {isTaken ? '✓ Taken' : 'Taken'}
                      </button>

                      {/* Not Taken Button */}
                      <button
                        disabled={isLoading}
                        onClick={() => handleAction(item.medicationId, 'Missed')}
                        className={`flex-1 sm:flex-initial px-5 py-2.5 rounded-2xl font-black text-sm flex items-center justify-center gap-2 transition-all shadow-sm active:scale-95 ${
                          isMissed
                            ? 'bg-red-700 text-white ring-2 ring-red-500 shadow-md'
                            : 'bg-red-50 hover:bg-red-100 text-red-700 border border-red-300'
                        }`}
                        title="Mark dose as Not Taken"
                      >
                        <XCircle className="w-4 h-4" />
                        {isMissed ? '✕ Not Taken' : 'Not Taken'}
                      </button>

                      {/* Delay 30m Button */}
                      <button
                        disabled={isLoading}
                        onClick={() => handleAction(item.medicationId, 'Delayed', 30)}
                        className={`px-3.5 py-2.5 rounded-2xl font-bold text-xs flex items-center justify-center gap-1.5 transition-all ${
                          isDelayed
                            ? 'bg-amber-600 text-white shadow-sm'
                            : 'bg-amber-50 hover:bg-amber-100 text-amber-900 border border-amber-200'
                        }`}
                        title="Delay by 30 minutes"
                      >
                        <Clock className="w-3.5 h-3.5" /> Delay
                      </button>

                      {/* Read Aloud Button */}
                      <button
                        onClick={() => speakText(`Medicine: ${item.name}, ${item.dosage}. Scheduled for ${item.scheduledTime}. ${item.instructions}`)}
                        className="p-2.5 rounded-2xl bg-slate-100 hover:bg-slate-200 text-slate-700 transition-all"
                        title="Read aloud for seniors"
                      >
                        <Volume2 className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      ) : (
        <div className="space-y-3">
          {allMeds.length === 0 ? (
            <div className="p-8 bg-white rounded-3xl border-2 border-slate-200 text-center space-y-2">
              <Pill className="w-10 h-10 text-slate-300 mx-auto" />
              <p className="font-bold text-slate-700">No Prescriptions Found</p>
              <p className="text-xs text-slate-400">
                Your caretaker can enter the doctor's prescribed medications from the Caretaker Portal.
              </p>
            </div>
          ) : (
            allMeds.map((med) => (
              <div
                key={med.medicationId}
                className="bg-white p-5 rounded-3xl border-2 border-slate-200 shadow-sm space-y-3 hover:border-emerald-300 transition-all"
              >
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div className="flex items-start gap-3.5">
                    <div className="w-12 h-12 rounded-2xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold shrink-0">
                      <Pill className="w-6 h-6" />
                    </div>
                    <div>
                      <div className="flex items-center gap-2 flex-wrap">
                        <h3 className="text-lg font-black text-slate-900">{med.name}</h3>
                        <span className="text-xs font-bold px-2.5 py-0.5 rounded-lg bg-emerald-100 text-emerald-800">
                          {med.dosage}
                        </span>
                        <span className="text-xs font-semibold px-2.5 py-0.5 rounded-lg bg-blue-100 text-blue-800">
                          {med.mealTiming || 'With Meal'}
                        </span>
                      </div>
                      <p className="text-xs text-slate-500 font-semibold mt-1">
                        Frequency: <strong>{med.frequency}</strong> · Scheduled: <strong>{med.schedule}</strong>
                      </p>
                    </div>
                  </div>

                  <div className="flex items-center gap-2 self-start sm:self-auto">
                    <span className="text-xs font-bold bg-emerald-50 text-emerald-800 border border-emerald-200 px-3 py-1 rounded-xl">
                      Active Doctor Prescription
                    </span>
                    <button
                      onClick={() => speakText(`Prescribed Medicine: ${med.name}, ${med.dosage}. Frequency: ${med.frequency}. Instructions: ${med.instructions || 'Take as directed by doctor.'}`)}
                      className="p-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 transition-colors"
                      title="Listen to prescription details"
                    >
                      <Volume2 className="w-4 h-4" />
                    </button>
                  </div>
                </div>

                {med.instructions && (
                  <div className="bg-slate-50 p-3.5 rounded-2xl border border-slate-200 text-xs font-medium text-slate-700 space-y-1">
                    <span className="font-bold text-slate-900 block">Doctor's Clinical Instructions:</span>
                    <p className="text-slate-600">{med.instructions}</p>
                  </div>
                )}
              </div>
            ))
          )}
        </div>
      )}
      </section>

      {/* 3. Hydration Water Tracker */}
      <section className="bg-blue-50/80 border-2 border-blue-200 p-6 rounded-3xl shadow-sm">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="flex items-center gap-4">
            <div className="w-14 h-14 rounded-2xl bg-blue-600 text-white flex items-center justify-center shadow-md">
              <Droplets className="w-8 h-8" />
            </div>
            <div>
              <h3 className="text-xl font-black text-slate-900">Hydration Tracker</h3>
              <p className="text-sm font-semibold text-slate-600">
                {hydration ? `${hydration.waterIntakeML} mL / ${hydration.targetML} mL (${hydration.glassesCount} glasses)` : 'Loading...'}
              </p>
            </div>
          </div>

          <button
            disabled={waterLoading}
            onClick={handleDrinkWater}
            className="bg-blue-600 hover:bg-blue-700 active:scale-95 text-white font-black px-6 py-3.5 rounded-2xl text-base flex items-center justify-center gap-2 shadow-md transition-all"
          >
            <Droplets className="w-5 h-5" /> + 1 Glass of Water (250 mL)
          </button>
        </div>

        {/* Progress Bar */}
        {hydration && (
          <div className="mt-4">
            <div className="w-full bg-blue-200 rounded-full h-4 overflow-hidden">
              <div
                className="bg-blue-600 h-4 rounded-full transition-all duration-500"
                style={{ width: `${Math.min(100, hydration.percentage)}%` }}
              />
            </div>
            <div className="flex justify-between text-xs font-bold text-blue-900 mt-1.5">
              <span>{hydration.percentage}% of daily goal</span>
              <span>Target: 8 Glasses</span>
            </div>
          </div>
        )}
      </section>

      {/* 4. Caregiver Connection */}
      <section>
        <h2 className="text-xl font-black text-slate-900 mb-3">Caregiver Connection</h2>
        <ConnectCaregiver
          patientId={patientId}
          onLinkChanged={onLinkChanged}
        />
      </section>
    </div>
  );
};
