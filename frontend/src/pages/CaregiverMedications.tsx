/**
 * CareMate AI — Caregiver Medication Manager
 * Caregiver can add, edit, and deactivate medications for their patient.
 */
import React, { useState, useEffect } from 'react';
import { Plus, Pencil, Trash2, Pill, Clock, Loader2, AlertCircle, CheckCircle2, X } from 'lucide-react';
import { api, MedicationResponse } from '../services/api';

interface Props {
  caregiverId: number;
  patientId: number;
  patientName: string;
}

const EMPTY_FORM = {
  name: '',
  dosage: '',
  schedule: '',
  frequency: '',
  mealTiming: 'After Meal',
  instructions: 'Take with water',
};

const DIABETES_PRESETS = [
  {
    label: 'Metformin 500mg',
    name: 'Metformin HCl (Glycomet)',
    dosage: '500 mg',
    frequency: 'Twice Daily',
    schedule: '08:30, 20:30',
    mealTiming: 'After Meal',
    instructions: 'Take with water after breakfast and dinner',
  },
  {
    label: 'Glimepiride 1mg',
    name: 'Glimepiride (Amaryl)',
    dosage: '1 mg',
    frequency: 'Once Daily (Morning)',
    schedule: '08:00',
    mealTiming: 'Before Breakfast',
    instructions: 'Take 15-30 mins before morning breakfast',
  },
  {
    label: 'Vildagliptin 50mg',
    name: 'Vildagliptin (Galvus)',
    dosage: '50 mg',
    frequency: 'Once Daily',
    schedule: '13:30',
    mealTiming: 'After Lunch',
    instructions: 'Swallow whole with water after lunch',
  },
  {
    label: 'Insulin Glargine 10U',
    name: 'Insulin Glargine (Lantus)',
    dosage: '10 Units',
    frequency: 'Once Daily (Night)',
    schedule: '22:00',
    mealTiming: 'Before Sleep',
    instructions: 'Subcutaneous injection at bedtime, rotate sites',
  },
  {
    label: 'Atorvastatin 10mg',
    name: 'Atorvastatin (Lipitor)',
    dosage: '10 mg',
    frequency: 'Once Daily (Night)',
    schedule: '21:30',
    mealTiming: 'After Meal',
    instructions: 'Take at night after dinner for lipid control',
  },
  {
    label: 'Neurobion B12',
    name: 'Methylcobalamin (Neurobion B12)',
    dosage: '1500 mcg',
    frequency: 'Once Daily',
    schedule: '14:00',
    mealTiming: 'After Meal',
    instructions: 'For diabetic peripheral neuropathy protection',
  },
];

export const CaregiverMedications: React.FC<Props> = ({ caregiverId, patientId, patientName }) => {
  const [meds, setMeds] = useState<MedicationResponse[]>([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [editingId, setEditingId] = useState<number | null>(null);
  const [form, setForm] = useState({ ...EMPTY_FORM });
  const [doctorName, setDoctorName] = useState('');
  const [saving, setSaving] = useState(false);
  const [toast, setToast] = useState<{ type: 'success' | 'error'; msg: string } | null>(null);

  const showToast = (type: 'success' | 'error', msg: string) => {
    setToast({ type, msg });
    setTimeout(() => setToast(null), 3500);
  };

  const loadMeds = async () => {
    try {
      const data = await api.getPatientMedications(patientId);
      setMeds(data);
    } catch {
      showToast('error', 'Failed to load medications.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadMeds(); }, [patientId]);

  const openAdd = () => {
    setEditingId(null);
    setForm({ ...EMPTY_FORM });
    setDoctorName('');
    setShowForm(true);
  };

  const openEdit = (med: MedicationResponse) => {
    setEditingId(med.medicationId);
    let doc = '';
    let instr = med.instructions || 'Take with water';
    if (instr.startsWith('[Prescribed by ')) {
      const closingIdx = instr.indexOf(']');
      if (closingIdx !== -1) {
        doc = instr.substring(15, closingIdx);
        instr = instr.substring(closingIdx + 1).trim();
      }
    }
    setDoctorName(doc);
    setForm({
      name: med.name,
      dosage: med.dosage,
      schedule: med.schedule,
      frequency: med.frequency,
      mealTiming: med.mealTiming || 'After Meal',
      instructions: instr,
    });
    setShowForm(true);
  };

  const handleSave = async () => {
    if (!form.name || !form.dosage || !form.schedule || !form.frequency) {
      showToast('error', 'Please fill all required fields.');
      return;
    }
    setSaving(true);
    const finalInstructions = doctorName.trim()
      ? `[Prescribed by ${doctorName.trim()}] ${form.instructions}`
      : form.instructions;

    try {
      if (editingId) {
        await api.caregiverUpdateMedication(caregiverId, editingId, { ...form, instructions: finalInstructions, patientId });
        showToast('success', 'Medication updated successfully.');
      } else {
        await api.caregiverAddMedication(caregiverId, patientId, { ...form, instructions: finalInstructions, patientId });
        showToast('success', 'Medication prescribed. Patient will receive scheduled reminders.');
      }
      setShowForm(false);
      loadMeds();
    } catch (err: any) {
      showToast('error', err.message || 'Save failed.');
    } finally {
      setSaving(false);
    }
  };

  const handleDelete = async (medId: number, medName: string) => {
    if (!confirm(`Deactivate "${medName}"? The patient will no longer receive reminders for this medication.`)) return;
    try {
      await api.caregiverDeleteMedication(caregiverId, medId);
      showToast('success', `"${medName}" deactivated.`);
      loadMeds();
    } catch {
      showToast('error', 'Failed to deactivate medication.');
    }
  };

  const inputCls = "w-full px-3 py-2.5 rounded-xl border-2 border-slate-200 focus:border-emerald-500 focus:outline-none text-sm text-slate-800 transition-colors";

  return (
    <div className="space-y-4">
      {/* Toast */}
      {toast && (
        <div className={`fixed top-4 right-4 z-50 flex items-center gap-2 px-4 py-3 rounded-2xl shadow-lg text-sm font-semibold text-white transition-all ${
          toast.type === 'success' ? 'bg-emerald-600' : 'bg-red-500'
        }`}>
          {toast.type === 'success'
            ? <CheckCircle2 className="w-4 h-4" />
            : <AlertCircle className="w-4 h-4" />}
          {toast.msg}
        </div>
      )}

      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-black text-slate-800">Doctor Prescriptions</h3>
          <p className="text-xs text-slate-500">For {patientName} · Enter doctor-prescribed medications to sync patient reminders</p>
        </div>
        <button
          onClick={openAdd}
          className="flex items-center gap-1.5 bg-emerald-600 hover:bg-emerald-700 text-white text-sm font-bold px-4 py-2.5 rounded-xl transition-colors shadow-sm"
        >
          <Plus className="w-4 h-4" /> Enter Doctor Prescription
        </button>
      </div>

      {/* Medication List */}
      {loading ? (
        <div className="flex justify-center py-12">
          <Loader2 className="w-7 h-7 animate-spin text-emerald-600" />
        </div>
      ) : meds.length === 0 ? (
        <div className="text-center py-12 bg-slate-50 rounded-2xl">
          <Pill className="w-10 h-10 text-slate-300 mx-auto mb-3" />
          <p className="text-slate-500 font-medium">No medications added yet.</p>
          <p className="text-slate-400 text-sm mt-1">Add the first prescription above.</p>
        </div>
      ) : (
        <div className="space-y-3">
          {meds.map(med => (
            <div key={med.medicationId}
              className="bg-white rounded-2xl border-2 border-slate-100 p-4 flex items-start justify-between gap-3">
              <div className="flex items-start gap-3 flex-1 min-w-0">
                <div className="w-10 h-10 rounded-xl bg-emerald-50 flex items-center justify-center shrink-0">
                  <Pill className="w-5 h-5 text-emerald-600" />
                </div>
                <div className="min-w-0">
                  <p className="font-bold text-slate-800 text-sm truncate">{med.name}</p>
                  <p className="text-xs text-slate-500 mt-0.5">{med.dosage} · {med.frequency}</p>
                  <div className="flex items-center gap-1 mt-1.5">
                    <Clock className="w-3 h-3 text-slate-400" />
                    <span className="text-xs text-slate-500">{med.schedule}</span>
                    <span className="text-xs text-slate-300 mx-1">·</span>
                    <span className="text-xs text-slate-500">{med.mealTiming}</span>
                  </div>
                  {med.instructions && (
                    <p className="text-xs text-slate-400 mt-1 italic truncate">{med.instructions}</p>
                  )}
                </div>
              </div>
              <div className="flex gap-1.5 shrink-0">
                <button onClick={() => openEdit(med)}
                  className="p-2 rounded-xl bg-slate-50 hover:bg-emerald-50 text-slate-500 hover:text-emerald-600 transition-colors">
                  <Pencil className="w-4 h-4" />
                </button>
                <button onClick={() => handleDelete(med.medicationId, med.name)}
                  className="p-2 rounded-xl bg-slate-50 hover:bg-red-50 text-slate-500 hover:text-red-500 transition-colors">
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Add/Edit Modal */}
      {showForm && (
        <div className="fixed inset-0 bg-black/40 backdrop-blur-sm z-50 flex items-end sm:items-center justify-center p-4">
          <div className="bg-white rounded-3xl shadow-2xl w-full max-w-md max-h-[90vh] overflow-y-auto">
            <div className="p-6">
              <div className="flex items-center justify-between mb-5">
                <h3 className="font-black text-slate-800 text-lg">
                  {editingId ? 'Edit Medication' : 'Add Medication'}
                </h3>
                <button onClick={() => setShowForm(false)}
                  className="p-2 rounded-xl hover:bg-slate-100 text-slate-500 transition-colors">
                  <X className="w-5 h-5" />
                </button>
              </div>

              <div className="space-y-3">
                {/* Quick Clinical Diabetes Presets */}
                {!editingId && (
                  <div className="p-3 bg-slate-50 rounded-2xl border border-slate-200 space-y-2">
                    <span className="block text-xs font-bold text-slate-500 uppercase tracking-wider">
                      ⚡ Quick Diabetes Presets (1-Tap Fill)
                    </span>
                    <div className="flex flex-wrap gap-1.5">
                      {DIABETES_PRESETS.map(p => (
                        <button
                          key={p.label}
                          type="button"
                          onClick={() => setForm({
                            name: p.name,
                            dosage: p.dosage,
                            frequency: p.frequency,
                            schedule: p.schedule,
                            mealTiming: p.mealTiming,
                            instructions: p.instructions
                          })}
                          className="text-xs font-bold px-2.5 py-1 rounded-xl bg-emerald-50 hover:bg-emerald-100 text-emerald-800 border border-emerald-200 transition-colors"
                        >
                          + {p.label}
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                <div>
                  <label className="block text-xs font-bold text-slate-600 mb-1">Medication Name *</label>
                  <input value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))}
                    className={inputCls} placeholder="e.g. Metformin HCl (Glycomet)" />
                </div>
                <div className="grid grid-cols-2 gap-3">
                  <div>
                    <label className="block text-xs font-bold text-slate-600 mb-1">Dosage *</label>
                    <input value={form.dosage} onChange={e => setForm(f => ({ ...f, dosage: e.target.value }))}
                      className={inputCls} placeholder="500 mg" />
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-600 mb-1">Frequency *</label>
                    <select value={form.frequency} onChange={e => setForm(f => ({ ...f, frequency: e.target.value }))}
                      className={inputCls}>
                      <option value="">Select</option>
                      <option>Once Daily</option>
                      <option>Twice Daily</option>
                      <option>Three Times Daily</option>
                      <option>Once Daily (Morning)</option>
                      <option>Once Daily (Night)</option>
                      <option>Every 8 Hours</option>
                    </select>
                  </div>
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-600 mb-1">
                    Schedule Times * <span className="text-slate-400 font-normal">(comma-separated, e.g. 08:00, 20:00)</span>
                  </label>
                  <input value={form.schedule} onChange={e => setForm(f => ({ ...f, schedule: e.target.value }))}
                    className={inputCls} placeholder="08:30, 20:30" />
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-600 mb-1">Meal Timing</label>
                  <select value={form.mealTiming} onChange={e => setForm(f => ({ ...f, mealTiming: e.target.value }))}
                    className={inputCls}>
                    <option>Before Meal</option>
                    <option>After Meal</option>
                    <option>With Meal</option>
                    <option>Before Breakfast</option>
                    <option>With Lunch</option>
                    <option>After Lunch</option>
                    <option>Before Sleep</option>
                    <option>Empty Stomach</option>
                  </select>
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-600 mb-1">Instructions</label>
                  <input value={form.instructions} onChange={e => setForm(f => ({ ...f, instructions: e.target.value }))}
                    className={inputCls} placeholder="Take with water after meal" />
                </div>
              </div>

              {/* Reminder note */}
              <div className="mt-4 bg-emerald-50 rounded-xl p-3 text-xs text-emerald-700 font-medium flex items-start gap-2">
                <span>🔔</span>
                <span>
                  Patient will receive in-app notifications at the scheduled times.
                  Missed doses will trigger automatic alerts to you as caregiver.
                </span>
              </div>

              <div className="flex gap-3 mt-5">
                <button onClick={() => setShowForm(false)}
                  className="flex-1 py-3 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold rounded-xl transition-colors text-sm">
                  Cancel
                </button>
                <button onClick={handleSave} disabled={saving}
                  className="flex-1 py-3 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl transition-colors text-sm flex items-center justify-center gap-2 disabled:opacity-60">
                  {saving && <Loader2 className="w-4 h-4 animate-spin" />}
                  {saving ? 'Saving...' : editingId ? 'Update' : 'Add Medication'}
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
