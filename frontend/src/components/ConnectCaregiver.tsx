/**
 * CareMate AI — ConnectCaregiver
 * Patient-side caregiver connection panel.
 * Supports:
 *   - Prominently showing Patient's own unique ID (e.g. #1)
 *   - Connecting by Caretaker ID (or email)
 *   - Approving incoming connection requests sent by Caretakers
 *   - Managing linked status and unlinking
 */
import React, { useState, useEffect, useCallback } from 'react';
import {
  HeartHandshake,
  Mail,
  Send,
  Clock,
  CheckCircle2,
  XCircle,
  Trash2,
  Loader2,
  AlertCircle,
  Phone,
  RefreshCw,
  Copy,
  Hash,
  UserCheck
} from 'lucide-react';
import { api, PatientLinkStatus, LinkRequestOut } from '../services/api';

interface Props {
  patientId: number;
  onLinkChanged?: () => void;
}

export const ConnectCaregiver: React.FC<Props> = ({ patientId, onLinkChanged }) => {
  const [status, setStatus] = useState<PatientLinkStatus | null>(null);
  const [incomingRequests, setIncomingRequests] = useState<LinkRequestOut[]>([]);
  const [loading, setLoading] = useState(true);
  
  // Connection method toggle: 'id' | 'email'
  const [connectMethod, setConnectMethod] = useState<'id' | 'email'>('id');
  const [caregiverIdInput, setCaregiverIdInput] = useState('');
  const [email, setEmail] = useState('');
  const [message, setMessage] = useState('');
  
  const [sending, setSending] = useState(false);
  const [cancelling, setCancelling] = useState(false);
  const [respondingId, setRespondingId] = useState<number | null>(null);
  const [error, setError] = useState('');
  const [successMsg, setSuccessMsg] = useState('');
  const [copied, setCopied] = useState(false);

  const load = useCallback(async () => {
    try {
      const [s, inc] = await Promise.all([
        api.getPatientLinkStatus(patientId),
        api.getPatientIncomingRequests(patientId),
      ]);
      setStatus(s);
      setIncomingRequests(inc);
    } catch {
      // silent
    } finally {
      setLoading(false);
    }
  }, [patientId]);

  useEffect(() => { load(); }, [load]);

  const copyPatientId = () => {
    navigator.clipboard.writeText(String(patientId));
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  /* ── Send link request by ID or Email ──────────────────────────────────── */
  const handleSend = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setSuccessMsg('');
    setSending(true);

    try {
      if (connectMethod === 'id') {
        const cid = parseInt(caregiverIdInput.replace(/[^0-9]/g, ''));
        if (!cid) {
          setError('Please enter a valid numeric Caretaker ID.');
          setSending(false);
          return;
        }
        await api.sendLinkRequestById(patientId, cid, message.trim() || undefined);
        setSuccessMsg(`Connection request sent to Caretaker #${cid}! Waiting for their approval.`);
        setCaregiverIdInput('');
      } else {
        if (!email.trim()) {
          setError('Please enter your caretaker\'s email.');
          setSending(false);
          return;
        }
        await api.sendLinkRequest(patientId, email.trim(), message.trim() || undefined);
        setSuccessMsg('Connection request sent! Waiting for your caretaker to approve.');
        setEmail('');
      }
      setMessage('');
      await load();
      onLinkChanged?.();
    } catch (err: any) {
      setError(err.message || 'Failed to send request.');
    } finally {
      setSending(false);
    }
  };

  /* ── Patient responds to incoming Caretaker request ────────────────────── */
  const handleRespondToIncoming = async (requestId: number, action: 'approved' | 'rejected') => {
    setRespondingId(requestId);
    setError('');
    try {
      await api.patientRespondToLinkRequest(requestId, action);
      await load();
      onLinkChanged?.();
    } catch (err: any) {
      setError(err.message || 'Failed to respond to request.');
    } finally {
      setRespondingId(null);
    }
  };

  /* ── Cancel / Unlink ──────────────────────────────────────────────────── */
  const handleCancel = async () => {
    if (!confirm('Cancel the connection request?')) return;
    setCancelling(true);
    try {
      await api.cancelLink(patientId);
      await load();
      onLinkChanged?.();
    } catch {
      setError('Failed to cancel. Please try again.');
    } finally {
      setCancelling(false);
    }
  };

  const handleUnlink = async () => {
    if (!confirm(`Disconnect from ${status?.caregiverName}? You will not receive caretaker medication monitoring until you connect again.`))
      return;
    setCancelling(true);
    try {
      await api.cancelLink(patientId);
      await load();
      onLinkChanged?.();
    } catch {
      setError('Failed to unlink. Please try again.');
    } finally {
      setCancelling(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-6">
        <Loader2 className="w-6 h-6 animate-spin text-emerald-600" />
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {/* ── 1. Your Patient ID Card (Always Visible) ─────────────────────────── */}
      <div className="bg-white border-2 border-emerald-200 rounded-3xl p-5 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 rounded-2xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold shrink-0">
            <Hash className="w-6 h-6" />
          </div>
          <div>
            <span className="text-[11px] font-bold uppercase tracking-wider text-emerald-700 block">
              Your Unique Senior Patient ID
            </span>
            <div className="flex items-center gap-2">
              <span className="text-2xl font-black text-slate-900">#{patientId}</span>
              <button
                onClick={copyPatientId}
                className="bg-emerald-50 hover:bg-emerald-100 text-emerald-800 text-xs font-bold px-2.5 py-1 rounded-xl flex items-center gap-1 border border-emerald-200 transition-colors"
              >
                <Copy className="w-3 h-3" />
                {copied ? 'Copied!' : 'Copy ID'}
              </button>
            </div>
            <p className="text-xs text-slate-500 mt-0.5">
              Give this ID to your caretaker so they can connect with you.
            </p>
          </div>
        </div>
      </div>

      {/* ── 2. Incoming Requests from Caregivers (Awaiting Patient Approval) ─── */}
      {incomingRequests.length > 0 && (
        <div className="bg-amber-50 border-2 border-amber-300 rounded-3xl p-5 shadow-md space-y-3 animate-pulse-subtle">
          <div className="flex items-center gap-2 text-amber-900 font-black text-sm">
            <UserCheck className="w-5 h-5 text-amber-600" />
            <span>Connection Request from Caretaker ({incomingRequests.length})</span>
          </div>

          <div className="space-y-3">
            {incomingRequests.map((req) => (
              <div
                key={req.requestId}
                className="bg-white p-4 rounded-2xl border border-amber-200 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-sm"
              >
                <div>
                  <div className="flex items-center gap-2">
                    <span className="font-black text-slate-900 text-base">{req.caregiverName}</span>
                    <span className="text-xs font-bold bg-amber-100 text-amber-800 px-2 py-0.5 rounded-lg">
                      Caretaker #{req.caregiverId} · {req.caregiverRelation || 'Family'}
                    </span>
                  </div>
                  {req.message && (
                    <p className="text-xs text-slate-600 mt-1 italic bg-amber-50/50 p-2 rounded-xl border border-amber-100">
                      "{req.message}"
                    </p>
                  )}
                  <p className="text-xs text-slate-400 mt-1">
                    Received {new Date(req.createdAt).toLocaleDateString('en-IN')}
                  </p>
                </div>

                <div className="flex gap-2 shrink-0">
                  <button
                    onClick={() => handleRespondToIncoming(req.requestId, 'approved')}
                    disabled={respondingId === req.requestId}
                    className="px-4 py-2.5 bg-emerald-600 hover:bg-emerald-700 active:scale-98 text-white font-bold text-xs rounded-xl transition-all flex items-center gap-1.5 shadow"
                  >
                    <CheckCircle2 className="w-4 h-4" />
                    Approve Connection
                  </button>
                  <button
                    onClick={() => handleRespondToIncoming(req.requestId, 'rejected')}
                    disabled={respondingId === req.requestId}
                    className="px-3 py-2.5 bg-slate-100 hover:bg-red-50 text-red-600 font-bold text-xs rounded-xl transition-all border border-slate-200"
                  >
                    <XCircle className="w-4 h-4" /> Decline
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* ── 3. Current Connection Status Card ─────────────────────────────────── */}
      {status?.linked ? (
        <div className="bg-emerald-50 border-2 border-emerald-300 rounded-3xl p-5 space-y-3">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 text-emerald-800 font-bold text-sm">
              <CheckCircle2 className="w-5 h-5 text-emerald-600" />
              <span>Connected to Caretaker</span>
            </div>
            <span className="bg-emerald-600 text-white text-xs font-black px-2.5 py-0.5 rounded-full">
              Active Link
            </span>
          </div>

          <div className="bg-white p-4 rounded-2xl border border-emerald-100 space-y-1">
            <p className="font-black text-slate-900 text-base">{status.caregiverName}</p>
            <p className="text-xs text-slate-500 font-semibold">
              Caretaker ID: #{status.caregiverId} · Relation: {status.caregiverRelation || 'Family'}
            </p>
            {status.caregiverPhone && (
              <p className="text-xs text-slate-600 flex items-center gap-1 mt-1">
                <Phone className="w-3.5 h-3.5 text-emerald-600" /> {status.caregiverPhone}
              </p>
            )}
          </div>

          <div className="flex justify-end pt-1">
            <button
              onClick={handleUnlink}
              disabled={cancelling}
              className="text-xs font-bold text-slate-400 hover:text-red-600 flex items-center gap-1 transition-colors"
            >
              <Trash2 className="w-3.5 h-3.5" /> Disconnect Caretaker
            </button>
          </div>
        </div>
      ) : status?.pendingStatus === 'pending' ? (
        /* ── Pending Outgoing Request Card ──────────────────────────────────── */
        <div className="bg-amber-50 border-2 border-amber-300 rounded-3xl p-5 space-y-3">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 text-amber-900 font-black text-sm">
              <Clock className="w-5 h-5 text-amber-600 animate-spin" />
              <span>Request Pending Caretaker Approval</span>
            </div>
            <span className="bg-amber-400 text-white text-xs font-black px-2.5 py-0.5 rounded-full">
              Awaiting Caretaker
            </span>
          </div>
          <p className="text-xs text-slate-600">
            A connection request has been sent. Your caretaker needs to click <strong>"Approve"</strong> in their portal to complete the link.
          </p>
          <button
            onClick={handleCancel}
            disabled={cancelling}
            className="text-xs font-bold text-slate-500 hover:text-red-600 flex items-center gap-1"
          >
            <XCircle className="w-3.5 h-3.5" /> Cancel Request
          </button>
        </div>
      ) : (
        /* ── Connect by ID / Email Form ─────────────────────────────────────── */
        <div className="bg-white border-2 border-slate-200 rounded-3xl p-6 shadow-sm space-y-4">
          <div>
            <h3 className="text-lg font-black text-slate-900 flex items-center gap-2">
              <HeartHandshake className="w-5 h-5 text-emerald-600" />
              Connect to Your Caretaker
            </h3>
            <p className="text-xs text-slate-500 mt-0.5">
              Enter your caretaker's unique ID to send them a connection invite.
            </p>
          </div>

          {/* Toggle between ID and Email */}
          <div className="flex bg-slate-100 p-1 rounded-xl max-w-xs text-xs font-bold">
            <button
              type="button"
              onClick={() => setConnectMethod('id')}
              className={`flex-1 py-1.5 rounded-lg transition-all ${
                connectMethod === 'id' ? 'bg-white text-emerald-800 shadow-sm' : 'text-slate-500'
              }`}
            >
              Connect by ID #
            </button>
            <button
              type="button"
              onClick={() => setConnectMethod('email')}
              className={`flex-1 py-1.5 rounded-lg transition-all ${
                connectMethod === 'email' ? 'bg-white text-emerald-800 shadow-sm' : 'text-slate-500'
              }`}
            >
              Connect by Email
            </button>
          </div>

          {error && (
            <div className="p-3 bg-red-50 text-red-700 text-xs font-semibold rounded-xl border border-red-200 flex items-center gap-2">
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span>{error}</span>
            </div>
          )}

          {successMsg && (
            <div className="p-3 bg-emerald-50 text-emerald-800 text-xs font-semibold rounded-xl border border-emerald-200 flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 shrink-0 text-emerald-600" />
              <span>{successMsg}</span>
            </div>
          )}

          <form onSubmit={handleSend} className="space-y-3">
            {connectMethod === 'id' ? (
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Caretaker's Unique ID *
                </label>
                <div className="relative">
                  <span className="text-slate-400 font-black absolute left-3.5 top-1/2 -translate-y-1/2">
                    #
                  </span>
                  <input
                    type="number"
                    required
                    placeholder="e.g. 1"
                    value={caregiverIdInput}
                    onChange={(e) => setCaregiverIdInput(e.target.value)}
                    className="w-full pl-8 pr-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-sm font-semibold outline-none"
                  />
                </div>
              </div>
            ) : (
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Caretaker's Email *
                </label>
                <div className="relative">
                  <Mail className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                  <input
                    type="email"
                    required
                    placeholder="rajesh@caremate.demo"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    className="w-full pl-10 pr-4 py-3 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-sm font-semibold outline-none"
                  />
                </div>
              </div>
            )}

            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">
                Optional Message
              </label>
              <input
                type="text"
                placeholder="e.g. Please approve so we can sync my diabetes prescriptions"
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                className="w-full px-4 py-2.5 rounded-2xl border-2 border-slate-200 focus:border-emerald-500 text-xs font-medium outline-none"
              />
            </div>

            <button
              type="submit"
              disabled={sending}
              className="w-full py-3.5 bg-emerald-600 hover:bg-emerald-700 active:scale-98 text-white font-black text-sm rounded-2xl shadow transition-all flex items-center justify-center gap-2 cursor-pointer disabled:opacity-50"
            >
              {sending ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin" />
                  Sending Request...
                </>
              ) : (
                <>
                  <Send className="w-4 h-4" />
                  Send Connection Request ➔
                </>
              )}
            </button>
          </form>
        </div>
      )}
    </div>
  );
};
