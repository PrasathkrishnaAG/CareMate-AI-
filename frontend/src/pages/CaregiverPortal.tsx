/**
 * CareMate AI — Caregiver Portal
 * Tabs: Dashboard | Medications | Alerts | Patients (switcher + link requests)
 */
import React, { useState, useEffect } from 'react';
import {
  ShieldAlert,
  Bell,
  CheckCircle2,
  XCircle,
  Clock,
  Sparkles,
  Pill,
  PhoneCall,
  Users,
  ChevronDown,
  Copy,
  Check,
  Hash,
  UserPlus,
  Send,
  AlertCircle,
} from 'lucide-react';
import {
  AdherenceAnalytics,
  CaregiverAlertItem,
  AdaptiveInsight,
  LinkRequestOut,
  CaregiverPatientItem,
  api,
} from '../services/api';
import { CaregiverMedications } from './CaregiverMedications';

interface CaregiverPortalProps {
  caregiverId: number;
  /** currently selected patient — controlled by parent */
  patientId: number;
  onPatientChange: (id: number) => void;
  patientName?: string;
}

type CaregiverTab = 'dashboard' | 'medications' | 'alerts' | 'patients';

export const CaregiverPortal: React.FC<CaregiverPortalProps> = ({
  caregiverId,
  patientId,
  onPatientChange,
  patientName = 'Patient',
}) => {
  const [tab, setTab]             = useState<CaregiverTab>('dashboard');
  const [analytics, setAnalytics] = useState<AdherenceAnalytics | null>(null);
  const [alerts, setAlerts]       = useState<CaregiverAlertItem[]>([]);
  const [insights, setInsights]   = useState<AdaptiveInsight[]>([]);
  const [requests, setRequests]   = useState<LinkRequestOut[]>([]);
  const [patients, setPatients]   = useState<CaregiverPatientItem[]>([]);
  const [responding, setResponding] = useState<number | null>(null);
  const [invitePatientId, setInvitePatientId] = useState('');
  const [inviteNote, setInviteNote] = useState('');
  const [inviting, setInviting] = useState(false);
  const [inviteMsg, setInviteMsg] = useState<{ type: 'success' | 'error'; text: string } | null>(null);
  const [copiedId, setCopiedId] = useState(false);

  const copyCaregiverId = () => {
    navigator.clipboard.writeText(String(caregiverId));
    setCopiedId(true);
    setTimeout(() => setCopiedId(false), 2000);
  };

  const handleInvitePatient = async (e: React.FormEvent) => {
    e.preventDefault();
    const pid = parseInt(invitePatientId.trim().replace(/^#/, ''), 10);
    if (isNaN(pid) || pid <= 0) {
      setInviteMsg({ type: 'error', text: 'Please enter a valid numeric Patient ID (e.g. 1, 2).' });
      return;
    }
    setInviting(true);
    setInviteMsg(null);
    try {
      await api.caregiverSendLinkRequestById(caregiverId, pid, inviteNote.trim() || undefined);
      setInviteMsg({
        type: 'success',
        text: `Connection request sent to Patient #${pid}! Once they tap 'Approve' in their Senior Portal, they will be connected.`
      });
      setInvitePatientId('');
      setInviteNote('');
      await loadData();
    } catch (err: any) {
      setInviteMsg({ type: 'error', text: err.message || 'Failed to send request' });
    } finally {
      setInviting(false);
    }
  };

  const loadData = async () => {
    try {
      const [anData, alData, inData, reqData, patData] = await Promise.all([
        api.getAnalytics(patientId),
        api.getCaregiverAlerts(caregiverId),
        api.getReminderInsights(patientId),
        api.getCaregiverLinkRequests(caregiverId),
        api.getCaregiverPatients(caregiverId),
      ]);
      setAnalytics(anData);
      setAlerts(alData);
      setInsights(inData);
      setRequests(reqData);
      setPatients(patData);
    } catch (e) {
      console.error('Failed to load caregiver data', e);
    }
  };

  const prevUnreadRef = React.useRef(0);

  const playAlertChime = () => {
    try {
      const AudioCtx = window.AudioContext || (window as any).webkitAudioContext;
      if (!AudioCtx) return;
      const ctx = new AudioCtx();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(523.25, ctx.currentTime);
      osc.frequency.setValueAtTime(659.25, ctx.currentTime + 0.15);
      osc.frequency.setValueAtTime(783.99, ctx.currentTime + 0.3);
      gain.gain.setValueAtTime(0.3, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.55);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 0.55);
    } catch {}
  };

  useEffect(() => {
    loadData();
    // Live polling every 4 seconds so missed dose alerts reflect immediately
    const timer = setInterval(() => {
      loadData();
    }, 4000);
    return () => clearInterval(timer);
  }, [caregiverId, patientId]);

  useEffect(() => {
    const unread = alerts.filter(a => a.status === 'Unread').length;
    if (unread > prevUnreadRef.current && prevUnreadRef.current !== 0) {
      playAlertChime();
    }
    prevUnreadRef.current = unread;
  }, [alerts]);

  const handleAcknowledge = async (alertId: number) => {
    try { await api.acknowledgeAlert(alertId); loadData(); }
    catch { alert('Failed to acknowledge alert'); }
  };

  const handleRespond = async (requestId: number, action: 'approved' | 'rejected') => {
    setResponding(requestId);
    try {
      await api.respondToLinkRequest(requestId, action);
      await loadData();  // refresh patients + requests
    } catch (err: any) {
      alert(err.message || 'Failed to respond');
    } finally {
      setResponding(null);
    }
  };

  const unreadAlerts   = alerts.filter(a => a.status === 'Unread').length;
  const pendingReqs    = requests.filter(r => r.status === 'pending').length;

  return (
    <div className="space-y-6 pb-20">
      {/* ── Hero ───────────────────────────────────────────────────────────── */}
      <div className="bg-gradient-to-r from-blue-900 to-indigo-950 text-white p-6 rounded-3xl shadow-lg">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="flex items-center gap-4">
            <div className="w-14 h-14 rounded-2xl bg-blue-600 flex items-center justify-center shadow-md">
              <ShieldAlert className="w-8 h-8" />
            </div>
            <div>
              <div className="flex items-center gap-2 flex-wrap mb-1">
                <span className="text-xs font-bold uppercase tracking-widest text-blue-300">
                  Caregiver Dashboard
                </span>
                <button
                  onClick={copyCaregiverId}
                  title="Click to copy your Caregiver ID"
                  className="bg-blue-800/90 hover:bg-blue-700 text-white text-xs font-bold px-2.5 py-0.5 rounded-lg border border-blue-400/40 flex items-center gap-1.5 cursor-pointer shadow-sm transition-all active:scale-95"
                >
                  <Hash className="w-3.5 h-3.5 text-blue-300" />
                  <span>Your Caregiver ID: <strong>#{caregiverId}</strong></span>
                  {copiedId ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5 text-blue-300" />}
                </button>
              </div>
              <h2 className="text-2xl font-black">Care Control Panel</h2>
              <p className="text-sm text-blue-200">
                {patients.length > 0 ? (
                  <>Monitoring: <strong>{patients.find(p => p.patientId === patientId)?.name || patientName}</strong></>
                ) : (
                  <span className="text-blue-300 italic">No patients connected yet — connect below</span>
                )}
              </p>
            </div>
          </div>
          <a
            href="tel:+919876543210"
            className="bg-white/10 hover:bg-white/20 text-white px-5 py-2.5 rounded-2xl text-sm font-bold flex items-center gap-2 border border-white/20 transition-all self-start sm:self-auto"
          >
            <PhoneCall className="w-4 h-4 text-emerald-400" /> Emergency Call
          </a>
        </div>
      </div>

      {/* ── Urgent Missed Medication Alert Banner ─────────────────────────── */}
      {alerts.filter(a => a.status === 'Unread').length > 0 && (
        <div className="bg-red-50 border-2 border-red-500 rounded-3xl p-5 shadow-lg space-y-3">
          <div className="flex items-center justify-between gap-3 flex-wrap">
            <div className="flex items-center gap-2.5 text-red-900 font-black text-base">
              <span className="relative flex h-3.5 w-3.5">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
                <span className="relative inline-flex rounded-full h-3.5 w-3.5 bg-red-600"></span>
              </span>
              <ShieldAlert className="w-5 h-5 text-red-600 shrink-0" />
              <span>🚨 Live Patient Adherence Alert ({alerts.filter(a => a.status === 'Unread').length} unread)</span>
            </div>
            <span className="bg-red-600 text-white text-xs font-black uppercase tracking-wider px-3 py-1 rounded-full">
              Attention Required
            </span>
          </div>

          <div className="space-y-2">
            {alerts.filter(a => a.status === 'Unread').map(al => (
              <div
                key={al.alertId}
                className="bg-white p-4 rounded-2xl border border-red-200 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-sm"
              >
                <div>
                  <div className="flex items-center gap-2 flex-wrap">
                    <span className={`text-xs font-black px-2.5 py-0.5 rounded-lg ${
                      al.severity === 'Critical' ? 'bg-red-600 text-white' : 'bg-amber-500 text-white'
                    }`}>
                      {al.alertType}
                    </span>
                    <span className="text-xs text-slate-500 font-semibold">
                      {new Date(al.createdAt).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                    </span>
                  </div>
                  <p className="font-bold text-slate-900 mt-1.5">{al.message}</p>
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <a
                    href="tel:+919876543210"
                    className="bg-emerald-600 hover:bg-emerald-700 text-white font-bold px-3 py-2 rounded-xl text-xs flex items-center gap-1.5 transition-all shadow-sm"
                  >
                    <PhoneCall className="w-3.5 h-3.5" /> Call Patient
                  </a>
                  <button
                    onClick={() => handleAcknowledge(al.alertId)}
                    className="bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold px-3 py-2 rounded-xl text-xs transition-all border border-slate-200"
                  >
                    Acknowledge
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* ── Patient Switcher (shown when multiple patients linked) ─────────── */}
      {patients.length > 1 && (
        <div className="bg-white border-2 border-slate-200 rounded-2xl p-4">
          <p className="text-xs font-bold text-slate-500 uppercase tracking-wider mb-2 flex items-center gap-1.5">
            <Users className="w-3.5 h-3.5" /> Switch Patient
          </p>
          <div className="flex flex-wrap gap-2">
            {patients.map(p => (
              <button
                key={p.patientId}
                onClick={() => onPatientChange(p.patientId)}
                className={`flex items-center gap-2 px-3 py-2 rounded-xl text-sm font-bold transition-all border-2 ${
                  p.patientId === patientId
                    ? 'bg-blue-600 text-white border-blue-600 shadow-sm'
                    : 'bg-slate-50 text-slate-700 border-slate-200 hover:border-blue-300'
                }`}
              >
                {p.name}
                <span className="text-xs opacity-70">({p.age}y)</span>
              </button>
            ))}
          </div>
        </div>
      )}

      {/* ── Tab Navigation ─────────────────────────────────────────────────── */}
      <div className="grid grid-cols-4 bg-slate-100 rounded-2xl p-1 gap-1">
        {(
          [
            { id: 'dashboard',   label: 'Dashboard',   icon: <Sparkles className="w-4 h-4" /> },
            { id: 'medications', label: 'Medicines',   icon: <Pill className="w-4 h-4" /> },
            { id: 'alerts',      label: `Alerts${unreadAlerts > 0 ? ` (${unreadAlerts})` : ''}`, icon: <Bell className="w-4 h-4" /> },
            { id: 'patients',    label: `Requests${pendingReqs > 0 ? ` (${pendingReqs})` : ''}`, icon: <Users className="w-4 h-4" /> },
          ] as { id: CaregiverTab; label: string; icon: React.ReactNode }[]
        ).map(t => (
          <button
            key={t.id}
            onClick={() => setTab(t.id)}
            className={`flex flex-col items-center justify-center gap-1 py-2.5 rounded-xl text-xs font-bold transition-all ${
              tab === t.id
                ? 'bg-white text-blue-700 shadow-sm'
                : 'text-slate-500 hover:text-slate-700'
            }`}
          >
            {t.icon}
            <span className="leading-tight text-center">{t.label}</span>
          </button>
        ))}
      </div>

      {/* ── DASHBOARD TAB ──────────────────────────────────────────────────── */}
      {tab === 'dashboard' && (
        <>
          {/* Quick Prescribe Medication Action Banner */}
          <div className="bg-gradient-to-r from-emerald-600 via-emerald-700 to-teal-800 text-white p-5 sm:p-6 rounded-3xl shadow-md flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="flex items-start gap-4">
              <div className="w-12 h-12 rounded-2xl bg-white/20 flex items-center justify-center shrink-0">
                <Pill className="w-6 h-6 text-white" />
              </div>
              <div>
                <span className="text-xs font-bold uppercase tracking-widest text-emerald-200 block">
                  Caregiver Prescription Control
                </span>
                <h3 className="text-xl font-black">Prescribe Medicine for Patient</h3>
                <p className="text-xs text-emerald-100 mt-1">
                  Enter new diabetes medications, adjust dosages, meal timings, or times. Prescriptions automatically trigger live patient reminders and escalation alerts.
                </p>
              </div>
            </div>
            <button
              onClick={() => setTab('medications')}
              className="bg-white hover:bg-emerald-50 text-emerald-900 font-black px-5 py-3 rounded-2xl text-sm transition-all shadow-md shrink-0 flex items-center justify-center gap-2 self-start sm:self-auto active:scale-98 cursor-pointer"
            >
              <Pill className="w-4 h-4 text-emerald-600" /> Prescribe Medicines ➔
            </button>
          </div>

          {analytics && (
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
              {[
                { label: '14-Day Adherence', value: `${analytics.adherenceRate}%`, badge: analytics.statusLabel,
                  badgeCls: analytics.statusLabel === 'Excellent' ? 'bg-emerald-100 text-emerald-800'
                    : analytics.statusLabel === 'Moderate' ? 'bg-amber-100 text-amber-800'
                    : 'bg-red-100 text-red-800',
                  sub: `${analytics.takenCount} Taken · ${analytics.delayedCount} Delayed · ${analytics.missedCount} Missed` },
                { label: 'Avg Response Delay', value: `${analytics.averageDelayMinutes}`, unit: 'mins',
                  valueCls: 'text-amber-600', sub: 'Alert to dose latency' },
                { label: 'Consecutive Misses', value: `${analytics.consecutiveMisses}`,
                  valueCls: analytics.consecutiveMisses >= 2 ? 'text-red-600' : 'text-slate-900',
                  sub: analytics.escalationTriggered ? '⚠️ Escalation Active' : 'Normal' },
                { label: 'Doses Monitored', value: `${analytics.totalScheduled}`,
                  sub: 'Prescription schedules' },
              ].map(card => (
                <div key={card.label} className="bg-white p-5 rounded-3xl border-2 border-slate-200 shadow-sm">
                  <span className="text-xs font-bold uppercase tracking-wider text-slate-400 block">{card.label}</span>
                  <div className="flex items-baseline gap-2 mt-2">
                    <span className={`text-3xl font-black ${(card as any).valueCls || 'text-slate-900'}`}>
                      {card.value}
                    </span>
                    {(card as any).unit && <span className="text-base font-bold text-slate-500">{(card as any).unit}</span>}
                    {(card as any).badge && (
                      <span className={`text-xs font-bold px-2 py-0.5 rounded-md ${(card as any).badgeCls}`}>
                        {(card as any).badge}
                      </span>
                    )}
                  </div>
                  <p className="text-xs text-slate-500 mt-1">{card.sub}</p>
                </div>
              ))}
            </div>
          )}

          {insights.length > 0 && (
            <div className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm space-y-4">
              <div className="flex items-center gap-2">
                <Sparkles className="w-6 h-6 text-blue-600" />
                <h3 className="text-xl font-black text-slate-900">AI Adaptive Behavioral Insights</h3>
              </div>
              <div className="space-y-3">
                {insights.map(insight => (
                  <div key={insight.medicationId}
                    className="bg-blue-50/60 p-4 rounded-2xl border border-blue-200 text-sm space-y-1.5">
                    <div className="flex justify-between items-center flex-wrap gap-2">
                      <h4 className="font-bold text-slate-900">{insight.medicationName}
                        <span className="text-slate-500 font-normal"> · {insight.currentScheduledTime}</span>
                      </h4>
                      {insight.suggestedShiftedTime && (
                        <span className="bg-blue-600 text-white font-bold px-2.5 py-0.5 rounded-xl text-xs">
                          → {insight.suggestedShiftedTime}
                        </span>
                      )}
                    </div>
                    <p className="text-slate-700"><strong>Strategy:</strong> {insight.recommendedStrategy}</p>
                    <p className="text-xs text-slate-500 italic">{insight.reasoning}</p>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      )}

      {/* ── MEDICATIONS TAB ────────────────────────────────────────────────── */}
      {tab === 'medications' && (
        <CaregiverMedications
          caregiverId={caregiverId}
          patientId={patientId}
          patientName={patientName}
        />
      )}

      {/* ── ALERTS TAB ─────────────────────────────────────────────────────── */}
      {tab === 'alerts' && (
        <div className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm space-y-4">
          <h3 className="text-xl font-black text-slate-900 flex items-center gap-2">
            <Bell className="w-6 h-6 text-red-600" />
            Escalation Notifications ({alerts.length})
          </h3>
          {alerts.length === 0 ? (
            <p className="text-sm text-slate-500 py-4 text-center">No alerts. Patient adherence is healthy.</p>
          ) : (
            <div className="space-y-3">
              {alerts.map(al => (
                <div key={al.alertId}
                  className={`p-4 rounded-2xl border-2 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-sm ${
                    al.status === 'Unread' ? 'bg-red-50/80 border-red-200' : 'bg-slate-50 border-slate-200 opacity-70'
                  }`}>
                  <div className="space-y-1">
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className={`text-xs font-bold px-2 py-0.5 rounded-lg ${
                        al.severity === 'Critical' ? 'bg-red-600 text-white' : 'bg-amber-500 text-white'
                      }`}>{al.alertType}</span>
                      <span className="text-xs text-slate-500">{new Date(al.createdAt).toLocaleString('en-IN')}</span>
                    </div>
                    <p className="font-semibold text-slate-900">{al.message}</p>
                  </div>
                  {al.status === 'Unread' ? (
                    <button onClick={() => handleAcknowledge(al.alertId)}
                      className="bg-blue-600 hover:bg-blue-700 text-white font-bold px-4 py-2 rounded-xl text-xs transition-all shrink-0">
                      Acknowledge
                    </button>
                  ) : (
                    <span className="text-xs font-bold text-slate-500 flex items-center gap-1 shrink-0">
                      <CheckCircle2 className="w-4 h-4 text-emerald-600" /> Acknowledged
                    </span>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* ── PATIENTS / REQUESTS TAB ────────────────────────────────────────── */}
      {tab === 'patients' && (
        <div className="space-y-5">

          {/* Connect Patient by ID Card */}
          <div className="bg-gradient-to-br from-blue-50 to-indigo-50/70 p-6 rounded-3xl border-2 border-blue-200 shadow-sm space-y-4">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <span className="text-xs font-bold uppercase tracking-wider text-blue-600 block">
                  Patient Linking & Approval
                </span>
                <h3 className="text-lg font-black text-slate-900 flex items-center gap-2">
                  <UserPlus className="w-5 h-5 text-blue-600" />
                  Connect Patient by Senior ID #
                </h3>
              </div>
              <button
                type="button"
                onClick={copyCaregiverId}
                className="bg-white hover:bg-slate-50 text-blue-900 text-xs font-bold px-3 py-1.5 rounded-xl border border-blue-200 flex items-center gap-1.5 shadow-sm transition-all cursor-pointer self-start sm:self-auto"
              >
                <span>Your Caretaker ID: <strong>#{caregiverId}</strong></span>
                {copiedId ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Copy className="w-3.5 h-3.5 text-blue-600" />}
              </button>
            </div>

            <p className="text-xs text-slate-600 leading-relaxed">
              Enter your senior patient's numeric ID (shown on their home screen, header, or sign-up confirmation) to send a connection request. Once they tap <strong>Approve</strong> in their portal, their doctor prescriptions and health status will sync to your dashboard.
            </p>

            <form onSubmit={handleInvitePatient} className="space-y-3">
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                <div className="sm:col-span-1">
                  <label className="block text-xs font-bold text-slate-700 mb-1">
                    Patient Senior ID # *
                  </label>
                  <div className="relative">
                    <span className="absolute left-3.5 top-1/2 -translate-y-1/2 font-bold text-slate-400 text-sm">#</span>
                    <input
                      type="number"
                      value={invitePatientId}
                      onChange={e => setInvitePatientId(e.target.value)}
                      placeholder="e.g. 1, 2"
                      required
                      min={1}
                      className="w-full pl-8 pr-3 py-2.5 rounded-xl border-2 border-slate-200 focus:border-blue-600 focus:outline-none text-sm font-bold bg-white"
                    />
                  </div>
                </div>

                <div className="sm:col-span-2">
                  <label className="block text-xs font-bold text-slate-700 mb-1">
                    Personal Note / Relationship (Optional)
                  </label>
                  <input
                    type="text"
                    value={inviteNote}
                    onChange={e => setInviteNote(e.target.value)}
                    placeholder="e.g. Hi, connecting to manage your doctor prescriptions."
                    className="w-full px-3 py-2.5 rounded-xl border-2 border-slate-200 focus:border-blue-600 focus:outline-none text-sm bg-white"
                  />
                </div>
              </div>

              {inviteMsg && (
                <div className={`p-3 rounded-xl text-xs font-semibold flex items-center gap-2 ${
                  inviteMsg.type === 'success' ? 'bg-emerald-50 text-emerald-800 border border-emerald-200' : 'bg-red-50 text-red-700 border border-red-200'
                }`}>
                  {inviteMsg.type === 'success' ? <CheckCircle2 className="w-4 h-4 shrink-0 text-emerald-600" /> : <AlertCircle className="w-4 h-4 shrink-0 text-red-600" />}
                  <span>{inviteMsg.text}</span>
                </div>
              )}

              <button
                type="submit"
                disabled={inviting}
                className="w-full sm:w-auto bg-blue-600 hover:bg-blue-700 text-white font-bold px-6 py-2.5 rounded-xl text-sm transition-all shadow-sm flex items-center justify-center gap-2 disabled:opacity-60 cursor-pointer"
              >
                {inviting ? (
                  <span className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                ) : (
                  <Send className="w-4 h-4" />
                )}
                Send Connection Request to Patient
              </button>
            </form>
          </div>

          {/* Pending Incoming Requests (Patient initiated -> Caregiver approves) */}
          {requests.filter(r => r.status === 'pending' && r.initiatedBy !== 'caregiver').length > 0 && (
            <div className="bg-white p-6 rounded-3xl border-2 border-emerald-200 shadow-sm space-y-4">
              <h3 className="text-lg font-black text-slate-900 flex items-center gap-2">
                <Clock className="w-5 h-5 text-emerald-600" />
                Incoming Connection Requests from Patients
                <span className="ml-auto bg-emerald-500 text-white text-xs font-bold px-2.5 py-0.5 rounded-full">
                  {requests.filter(r => r.status === 'pending' && r.initiatedBy !== 'caregiver').length} awaiting your approval
                </span>
              </h3>

              <div className="space-y-3">
                {requests.filter(r => r.status === 'pending' && r.initiatedBy !== 'caregiver').map(req => (
                  <div key={req.requestId}
                    className="bg-emerald-50/60 border-2 border-emerald-200 rounded-2xl p-4 space-y-3">
                    <div className="flex items-start justify-between gap-2 flex-wrap">
                      <div>
                        <div className="flex items-center gap-2">
                          <p className="font-black text-slate-800 text-base">{req.patientName}</p>
                          <span className="bg-emerald-100 text-emerald-800 text-xs font-bold px-2 py-0.5 rounded-lg border border-emerald-200">
                            Patient ID #{req.patientId}
                          </span>
                        </div>
                        <p className="text-xs text-slate-500 mt-0.5">
                          Age {req.patientAge} · Requested on{' '}
                          {new Date(req.createdAt).toLocaleDateString('en-IN', {
                            day: 'numeric', month: 'short', year: 'numeric'
                          })}
                        </p>
                      </div>
                      <span className="bg-emerald-600 text-white text-xs font-bold px-2.5 py-0.5 rounded-full flex items-center gap-1 shrink-0">
                        <Clock className="w-3 h-3" /> Needs Your Approval
                      </span>
                    </div>

                    {req.message && (
                      <p className="text-sm text-slate-600 italic bg-white border border-emerald-200 rounded-xl px-3 py-2">
                        "{req.message}"
                      </p>
                    )}

                    <div className="flex gap-2">
                      <button
                        onClick={() => handleRespond(req.requestId, 'approved')}
                        disabled={responding === req.requestId}
                        className="flex-1 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl text-sm transition-colors flex items-center justify-center gap-1.5 disabled:opacity-60 cursor-pointer shadow-sm"
                      >
                        {responding === req.requestId
                          ? <span className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                          : <CheckCircle2 className="w-4 h-4" />}
                        Approve & Connect
                      </button>
                      <button
                        onClick={() => handleRespond(req.requestId, 'rejected')}
                        disabled={responding === req.requestId}
                        className="flex-1 py-2.5 bg-slate-100 hover:bg-red-50 text-red-600 font-bold rounded-xl text-sm transition-colors flex items-center justify-center gap-1.5 disabled:opacity-60 border-2 border-slate-200 hover:border-red-200 cursor-pointer"
                      >
                        <XCircle className="w-4 h-4" /> Decline
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Pending Outgoing Requests (Caregiver initiated -> Waiting for Patient to approve) */}
          {requests.filter(r => r.status === 'pending' && r.initiatedBy === 'caregiver').length > 0 && (
            <div className="bg-white p-6 rounded-3xl border-2 border-amber-200 shadow-sm space-y-4">
              <h3 className="text-lg font-black text-slate-900 flex items-center gap-2">
                <Clock className="w-5 h-5 text-amber-500" />
                Sent Requests (Awaiting Patient Approval)
                <span className="ml-auto bg-amber-500 text-white text-xs font-bold px-2.5 py-0.5 rounded-full">
                  {requests.filter(r => r.status === 'pending' && r.initiatedBy === 'caregiver').length} pending
                </span>
              </h3>

              <div className="space-y-3">
                {requests.filter(r => r.status === 'pending' && r.initiatedBy === 'caregiver').map(req => (
                  <div key={req.requestId}
                    className="bg-amber-50 border-2 border-amber-200 rounded-2xl p-4 space-y-2">
                    <div className="flex items-start justify-between gap-2 flex-wrap">
                      <div>
                        <div className="flex items-center gap-2">
                          <p className="font-black text-slate-800 text-base">{req.patientName || `Patient #${req.patientId}`}</p>
                          <span className="bg-amber-100 text-amber-800 text-xs font-bold px-2 py-0.5 rounded-lg border border-amber-300">
                            Patient ID #{req.patientId}
                          </span>
                        </div>
                        <p className="text-xs text-slate-500 mt-0.5">
                          Sent on{' '}
                          {new Date(req.createdAt).toLocaleDateString('en-IN', {
                            day: 'numeric', month: 'short', year: 'numeric'
                          })}
                        </p>
                      </div>
                      <span className="bg-amber-500 text-white text-xs font-bold px-2.5 py-1 rounded-full flex items-center gap-1.5 shrink-0">
                        <Clock className="w-3.5 h-3.5" /> Waiting for Patient to Approve
                      </span>
                    </div>

                    {req.message && (
                      <p className="text-sm text-slate-600 italic bg-white border border-amber-200 rounded-xl px-3 py-2">
                        "{req.message}"
                      </p>
                    )}
                    <p className="text-xs text-slate-500">
                      💡 <em>The patient will see this connection request under their "Caregiver Connection" panel to approve.</em>
                    </p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {requests.filter(r => r.status === 'pending').length === 0 && (
            <div className="bg-slate-50 border-2 border-dashed border-slate-200 rounded-2xl p-4 text-center text-slate-400 text-xs font-semibold">
              No pending connection requests currently. Use the form above to invite your patient!
            </div>
          )}

          {/* Linked patients list */}
          <div className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm space-y-4">
            <h3 className="text-lg font-black text-slate-900 flex items-center gap-2">
              <Users className="w-5 h-5 text-blue-600" />
              My Patients ({patients.length})
            </h3>

            {patients.length === 0 ? (
              <p className="text-sm text-slate-400 text-center py-4">
                No linked patients yet. Approve a request to get started.
              </p>
            ) : (
              <div className="space-y-2">
                {patients.map(p => (
                  <div key={p.patientId}
                    className={`flex items-center justify-between p-4 rounded-2xl border-2 cursor-pointer transition-all ${
                      p.patientId === patientId
                        ? 'bg-blue-50 border-blue-300'
                        : 'bg-slate-50 border-slate-200 hover:border-blue-200'
                    }`}
                    onClick={() => onPatientChange(p.patientId)}
                  >
                    <div>
                      <p className="font-bold text-slate-800">{p.name}</p>
                      <p className="text-xs text-slate-500">{p.age} yrs · {p.gender}</p>
                      {p.diabetesInfo && (
                        <p className="text-xs text-slate-400 mt-0.5 truncate max-w-[180px]">{p.diabetesInfo}</p>
                      )}
                    </div>
                    {p.patientId === patientId && (
                      <span className="bg-blue-600 text-white text-xs font-bold px-2.5 py-1 rounded-full shrink-0">
                        Active
                      </span>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* Past requests history */}
          {requests.filter(r => r.status !== 'pending').length > 0 && (
            <details className="bg-white rounded-3xl border-2 border-slate-200 overflow-hidden">
              <summary className="px-6 py-4 cursor-pointer text-sm font-bold text-slate-500 flex items-center gap-2 select-none list-none">
                <ChevronDown className="w-4 h-4" /> Past Requests ({requests.filter(r => r.status !== 'pending').length})
              </summary>
              <div className="px-6 pb-5 space-y-2">
                {requests.filter(r => r.status !== 'pending').map(req => (
                  <div key={req.requestId}
                    className="flex items-center justify-between p-3 bg-slate-50 rounded-xl text-sm">
                    <div>
                      <p className="font-bold text-slate-700">{req.patientName}</p>
                      <p className="text-xs text-slate-400">{new Date(req.createdAt).toLocaleDateString('en-IN')}</p>
                    </div>
                    <span className={`text-xs font-bold px-2.5 py-0.5 rounded-full ${
                      req.status === 'approved' ? 'bg-emerald-100 text-emerald-700'
                      : req.status === 'rejected' ? 'bg-red-100 text-red-700'
                      : 'bg-slate-200 text-slate-600'
                    }`}>
                      {req.status}
                    </span>
                  </div>
                ))}
              </div>
            </details>
          )}
        </div>
      )}
    </div>
  );
};
