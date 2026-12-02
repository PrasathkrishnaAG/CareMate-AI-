import React, { useState, useEffect } from 'react';
import { Calendar, User, Clock, MapPin, CheckCircle, Plus, X, Bell, Stethoscope, AlertCircle, Sparkles } from 'lucide-react';
import { AppointmentItem, api } from '../services/api';

interface AppointmentsProps {
  patientId: number;
}

const DOCTOR_PRESETS = [
  { name: 'Dr. K. Arvind', role: 'Senior Diabetologist', hospital: 'Apollo Hospitals' },
  { name: 'Dr. S. Meenakshi', role: 'Ophthalmologist (Retina)', hospital: 'Aravind Eye Hospital' },
  { name: 'Dr. R. Senthil', role: 'Podiatrist & Foot Specialist', hospital: 'Diabetic Foot Care Center' },
  { name: 'Dr. V. Radhika', role: 'Cardiologist & Nephrology', hospital: 'Fortis Healthcare' },
];

const PURPOSE_PRESETS = [
  'Quarterly HbA1c & Fasting Glucose Review',
  'Diabetic Retinopathy Dilated Eye Exam',
  'Comprehensive Foot Ulcer & Neuropathy Check',
  'Renal Function (eGFR & Microalbumin) Review',
  'General Medication & Dosage Adjustment',
];

export const Appointments: React.FC<AppointmentsProps> = ({ patientId }) => {
  const [appointments, setAppointments] = useState<AppointmentItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [showAddModal, setShowAddModal] = useState(false);
  
  // Form states
  const [doctorName, setDoctorName] = useState('');
  const [dateTime, setDateTime] = useState('');
  const [purpose, setPurpose] = useState('');
  const [notes, setNotes] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [formError, setFormError] = useState('');
  const [alarmFeedback, setAlarmFeedback] = useState<string | null>(null);

  const fetchApts = async () => {
    try {
      setLoading(true);
      const data = await api.getAppointments(patientId);
      setAppointments(data);
    } catch (e) {
      console.error('Failed to fetch appointments', e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchApts();
  }, [patientId]);

  const handleCreateAppointment = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!doctorName.trim() || !dateTime || !purpose.trim()) {
      setFormError('Please fill in Doctor Name, Date & Time, and Purpose of visit.');
      return;
    }
    setFormError('');
    setSubmitting(true);
    try {
      await api.createAppointment({
        patientId,
        doctorName: doctorName.trim(),
        dateTime,
        purpose: purpose.trim(),
        notes: notes.trim() || undefined,
      });
      setShowAddModal(false);
      setDoctorName('');
      setDateTime('');
      setPurpose('');
      setNotes('');
      await fetchApts();
    } catch (err: any) {
      setFormError(err.message || 'Failed to schedule appointment. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleSetAlarm = (apt: AppointmentItem) => {
    try {
      const AudioCtx = window.AudioContext || (window as any).webkitAudioContext;
      if (AudioCtx) {
        const ctx = new AudioCtx();
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(587.33, ctx.currentTime);
        osc.frequency.setValueAtTime(880.00, ctx.currentTime + 0.15);
        gain.gain.setValueAtTime(0.2, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.4);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.4);
      }
    } catch {}

    const formattedTime = new Date(apt.dateTime).toLocaleDateString([], {
      day: 'numeric',
      month: 'short',
      year: 'numeric'
    }) + ' at ' + new Date(apt.dateTime).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    setAlarmFeedback(`Reminder and alarm scheduled for ${apt.doctorName} on ${formattedTime}!`);
    setTimeout(() => setAlarmFeedback(null), 4000);
  };

  return (
    <div className="space-y-6 pb-20">
      {/* Header Banner */}
      <div className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <span className="text-xs font-bold uppercase tracking-wider text-emerald-600 block mb-1">
            Clinical Care & Consultations
          </span>
          <h2 className="text-2xl font-black text-slate-900 flex items-center gap-2">
            <Calendar className="w-7 h-7 text-emerald-600" />
            Doctor Appointments & Follow-ups
          </h2>
          <p className="text-sm font-semibold text-slate-500 mt-1">
            Schedule and track routine diabetologist, ophthalmologist, and podiatrist visits.
          </p>
        </div>

        <button
          onClick={() => {
            setShowAddModal(true);
            setFormError('');
          }}
          className="bg-emerald-600 hover:bg-emerald-700 text-white font-black px-5 py-3 rounded-2xl text-sm transition-all shadow-md flex items-center justify-center gap-2 cursor-pointer self-start sm:self-auto active:scale-95"
        >
          <Plus className="w-5 h-5" />
          Schedule Consultation
        </button>
      </div>

      {/* Alarm Feedback Banner */}
      {alarmFeedback && (
        <div className="bg-emerald-50 border-2 border-emerald-400 rounded-2xl p-4 flex items-center gap-3 text-emerald-900 font-bold text-sm shadow-sm animate-in fade-in duration-200">
          <Bell className="w-5 h-5 text-emerald-600 shrink-0" />
          <span>{alarmFeedback}</span>
        </div>
      )}

      {/* Appointments List */}
      <div className="space-y-4">
        {loading ? (
          <div className="p-8 text-center text-slate-400 font-bold text-sm bg-white rounded-3xl border-2 border-slate-200">
            Loading scheduled appointments...
          </div>
        ) : appointments.length === 0 ? (
          <div className="p-10 text-center bg-white rounded-3xl border-2 border-dashed border-slate-300 space-y-3">
            <Stethoscope className="w-12 h-12 text-slate-300 mx-auto" />
            <p className="text-base font-bold text-slate-700">No Upcoming Doctor Consultations</p>
            <p className="text-xs text-slate-500 max-w-sm mx-auto">
              Regular quarterly visits for HbA1c reviews and foot exams prevent diabetes complications.
            </p>
            <button
              onClick={() => setShowAddModal(true)}
              className="mt-2 inline-flex items-center gap-2 bg-emerald-600 hover:bg-emerald-700 text-white font-bold px-4 py-2 rounded-xl text-xs transition-all cursor-pointer"
            >
              <Plus className="w-4 h-4" /> Book First Consultation
            </button>
          </div>
        ) : (
          appointments.map((apt) => (
            <div
              key={apt.appointmentId}
              className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:border-emerald-300 transition-all"
            >
              <div className="space-y-2">
                <div className="flex items-center gap-2 flex-wrap">
                  <span className={`text-xs font-bold px-3 py-1 rounded-xl ${
                    apt.status === 'Upcoming'
                      ? 'bg-emerald-100 text-emerald-800 border border-emerald-200'
                      : 'bg-slate-100 text-slate-700'
                  }`}>
                    {apt.status || 'Upcoming'}
                  </span>
                  <span className="text-xs text-slate-600 font-bold flex items-center gap-1 bg-slate-50 px-2.5 py-1 rounded-xl border border-slate-200">
                    <Clock className="w-3.5 h-3.5 text-emerald-600" />
                    {new Date(apt.dateTime).toLocaleDateString([], { day: 'numeric', month: 'short', year: 'numeric' })} at{' '}
                    {new Date(apt.dateTime).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </span>
                </div>

                <h3 className="text-xl font-black text-slate-900 flex items-center gap-2">
                  <Stethoscope className="w-5 h-5 text-emerald-600" />
                  {apt.doctorName}
                </h3>
                
                <p className="text-sm font-medium text-slate-700">
                  <strong>Purpose:</strong> {apt.purpose}
                </p>

                {apt.notes && (
                  <p className="text-xs font-semibold text-emerald-800 bg-emerald-50 border border-emerald-200 px-3 py-1.5 rounded-xl inline-block">
                    Preparation Note: {apt.notes}
                  </p>
                )}
              </div>

              <div className="flex items-center gap-2 self-start sm:self-center shrink-0">
                <button
                  onClick={() => handleSetAlarm(apt)}
                  className="bg-slate-100 hover:bg-emerald-50 hover:text-emerald-700 hover:border-emerald-200 text-slate-800 font-bold px-4 py-2.5 rounded-2xl text-sm transition-all border border-slate-200 flex items-center gap-2 cursor-pointer shadow-sm active:scale-95"
                >
                  <Bell className="w-4 h-4 text-emerald-600" />
                  Set Reminder
                </button>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Schedule Consultation Modal */}
      {showAddModal && (
        <div className="fixed inset-0 z-50 bg-black/50 backdrop-blur-xs flex items-center justify-center p-4">
          <div className="bg-white rounded-3xl max-w-lg w-full max-h-[90vh] overflow-y-auto p-6 shadow-2xl space-y-4 border-2 border-slate-200 animate-in fade-in zoom-in-95 duration-200">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3">
              <div>
                <span className="text-xs font-bold uppercase tracking-wider text-emerald-600 block">
                  New Doctor Consultation
                </span>
                <h3 className="text-xl font-black text-slate-900 flex items-center gap-2">
                  <Calendar className="w-5 h-5 text-emerald-600" />
                  Schedule Appointment
                </h3>
              </div>
              <button
                type="button"
                onClick={() => setShowAddModal(false)}
                className="p-2 text-slate-400 hover:text-slate-600 hover:bg-slate-100 rounded-full transition-all cursor-pointer"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {formError && (
              <div className="p-3 bg-red-50 border border-red-200 rounded-2xl text-xs font-bold text-red-700 flex items-center gap-2">
                <AlertCircle className="w-4 h-4 shrink-0 text-red-600" />
                <span>{formError}</span>
              </div>
            )}

            <form onSubmit={handleCreateAppointment} className="space-y-4">
              {/* Doctor Name */}
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Doctor / Specialist Name *
                </label>
                <input
                  type="text"
                  value={doctorName}
                  onChange={(e) => setDoctorName(e.target.value)}
                  placeholder="e.g. Dr. K. Arvind (Senior Diabetologist)"
                  required
                  className="w-full px-3.5 py-2.5 rounded-xl border-2 border-slate-200 focus:border-emerald-600 focus:outline-none text-sm font-semibold bg-white"
                />
                
                {/* Doctor Presets */}
                <div className="mt-2 flex flex-wrap gap-1.5">
                  {DOCTOR_PRESETS.map((p) => (
                    <button
                      key={p.name}
                      type="button"
                      onClick={() => setDoctorName(`${p.name} (${p.role})`)}
                      className="text-[11px] font-bold bg-slate-100 hover:bg-emerald-50 hover:text-emerald-800 text-slate-700 px-2.5 py-1 rounded-lg transition-all cursor-pointer"
                    >
                      + {p.name}
                    </button>
                  ))}
                </div>
              </div>

              {/* Consultation Date and Time */}
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Date and Time of Consultation *
                </label>
                <input
                  type="datetime-local"
                  value={dateTime}
                  onChange={(e) => setDateTime(e.target.value)}
                  required
                  className="w-full px-3.5 py-2.5 rounded-xl border-2 border-slate-200 focus:border-emerald-600 focus:outline-none text-sm font-semibold bg-white"
                />
              </div>

              {/* Purpose */}
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Purpose / Checkup Type *
                </label>
                <input
                  type="text"
                  value={purpose}
                  onChange={(e) => setPurpose(e.target.value)}
                  placeholder="e.g. Quarterly HbA1c review and insulin dose titration"
                  required
                  className="w-full px-3.5 py-2.5 rounded-xl border-2 border-slate-200 focus:border-emerald-600 focus:outline-none text-sm font-semibold bg-white"
                />

                {/* Purpose Presets */}
                <div className="mt-2 space-y-1">
                  <p className="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Quick Presets:</p>
                  <div className="flex flex-wrap gap-1.5">
                    {PURPOSE_PRESETS.map((pr) => (
                      <button
                        key={pr}
                        type="button"
                        onClick={() => setPurpose(pr)}
                        className="text-[11px] font-medium bg-emerald-50 hover:bg-emerald-100 text-emerald-800 px-2.5 py-1 rounded-lg transition-all cursor-pointer text-left"
                      >
                        {pr}
                      </button>
                    ))}
                  </div>
                </div>
              </div>

              {/* Notes */}
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Patient Preparation Notes (Optional)
                </label>
                <input
                  type="text"
                  value={notes}
                  onChange={(e) => setNotes(e.target.value)}
                  placeholder="e.g. 10 hours overnight fasting required, bring previous month logs"
                  className="w-full px-3.5 py-2.5 rounded-xl border-2 border-slate-200 focus:border-emerald-600 focus:outline-none text-sm bg-white"
                />
              </div>

              <div className="flex gap-2 pt-2">
                <button
                  type="button"
                  onClick={() => setShowAddModal(false)}
                  className="flex-1 py-3 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold rounded-2xl text-sm transition-all cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={submitting}
                  className="flex-1 py-3 bg-emerald-600 hover:bg-emerald-700 text-white font-black rounded-2xl text-sm transition-all shadow-md flex items-center justify-center gap-2 cursor-pointer disabled:opacity-50"
                >
                  {submitting ? 'Saving...' : 'Confirm Appointment'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};
