/**
 * CareMate AI — Notification Bell
 * Shows unread medication missed alerts for the logged-in patient/caregiver.
 * In-app notifications: bell with badge, dropdown list.
 */
import React, { useState, useEffect, useRef } from 'react';
import { Bell, X, CheckCheck, Pill, AlertTriangle, Info } from 'lucide-react';
import { api, CaregiverAlertItem } from '../services/api';

interface Props {
  userId: number;
  role: 'patient' | 'caregiver';
}

const severityIcon = (severity: string) => {
  if (severity === 'Critical' || severity === 'Warning')
    return <AlertTriangle className="w-4 h-4 text-amber-500 shrink-0 mt-0.5" />;
  return <Info className="w-4 h-4 text-blue-500 shrink-0 mt-0.5" />;
};

export const NotificationBell: React.FC<Props> = ({ userId, role }) => {
  const [alerts, setAlerts] = useState<CaregiverAlertItem[]>([]);
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);

  const unread = alerts.filter(a => a.status === 'Unread').length;

  const loadAlerts = async () => {
    try {
      if (role === 'caregiver') {
        const data = await api.getCaregiverAlerts(userId);
        setAlerts(data);
      } else {
        const data = await api.getPatientNotifications(userId);
        setAlerts(data);
      }
    } catch {
      // Silent fail
    }
  };

  useEffect(() => {
    loadAlerts();
    // Poll every 60 s for new notifications
    const timer = setInterval(loadAlerts, 60_000);
    return () => clearInterval(timer);
  }, [userId, role]);

  // Close on outside click
  useEffect(() => {
    const handler = (e: MouseEvent) => {
      if (ref.current && !ref.current.contains(e.target as Node)) setOpen(false);
    };
    document.addEventListener('mousedown', handler);
    return () => document.removeEventListener('mousedown', handler);
  }, []);

  const acknowledge = async (alertId: number) => {
    try {
      await api.acknowledgeAlert(alertId);
      setAlerts(prev =>
        prev.map(a => a.alertId === alertId ? { ...a, status: 'Acknowledged' } : a)
      );
    } catch {}
  };

  const clearAll = async () => {
    const unreadAlerts = alerts.filter(a => a.status === 'Unread');
    await Promise.all(unreadAlerts.map(a => api.acknowledgeAlert(a.alertId).catch(() => {})));
    setAlerts(prev => prev.map(a => ({ ...a, status: 'Acknowledged' })));
  };

  return (
    <div className="relative" ref={ref}>
      <button
        aria-label={`Notifications ${unread > 0 ? `(${unread} unread)` : ''}`}
        onClick={() => setOpen(v => !v)}
        className="relative p-2 rounded-xl hover:bg-slate-100 transition-colors"
      >
        <Bell className="w-5 h-5 text-slate-600" />
        {unread > 0 && (
          <span className="absolute -top-0.5 -right-0.5 min-w-[18px] h-[18px] bg-red-500 text-white text-[10px] font-black rounded-full flex items-center justify-center px-1">
            {unread > 9 ? '9+' : unread}
          </span>
        )}
      </button>

      {open && (
        <div className="absolute right-0 top-full mt-2 w-80 bg-white rounded-2xl shadow-2xl border border-slate-100 z-50 overflow-hidden">
          {/* Header */}
          <div className="flex items-center justify-between px-4 py-3 border-b border-slate-100">
            <div className="flex items-center gap-2">
              <Bell className="w-4 h-4 text-slate-600" />
              <span className="font-black text-sm text-slate-800">Notifications</span>
              {unread > 0 && (
                <span className="bg-red-100 text-red-600 text-xs font-bold px-2 py-0.5 rounded-full">
                  {unread} new
                </span>
              )}
            </div>
            <div className="flex gap-1">
              {unread > 0 && (
                <button onClick={clearAll}
                  className="flex items-center gap-1 text-xs text-emerald-600 font-semibold hover:underline px-2 py-1 rounded-lg hover:bg-emerald-50 transition-colors">
                  <CheckCheck className="w-3 h-3" /> All read
                </button>
              )}
              <button onClick={() => setOpen(false)}
                className="p-1 rounded-lg hover:bg-slate-100 text-slate-400 transition-colors">
                <X className="w-4 h-4" />
              </button>
            </div>
          </div>

          {/* Alert List */}
          <div className="max-h-80 overflow-y-auto">
            {alerts.length === 0 ? (
              <div className="text-center py-10 px-4">
                <Bell className="w-8 h-8 text-slate-200 mx-auto mb-2" />
                <p className="text-slate-400 text-sm font-medium">No notifications yet.</p>
              </div>
            ) : (
              alerts.map(alert => (
                <div
                  key={alert.alertId}
                  className={`flex items-start gap-3 px-4 py-3 border-b border-slate-50 hover:bg-slate-50 transition-colors ${
                    alert.status === 'Unread' ? 'bg-amber-50/40' : ''
                  }`}
                >
                  {alert.status === 'Unread' && (
                    <span className="w-2 h-2 rounded-full bg-red-500 shrink-0 mt-1.5" />
                  )}
                  {alert.status !== 'Unread' && (
                    <span className="w-2 h-2 rounded-full bg-transparent shrink-0 mt-1.5" />
                  )}
                  <div className="flex-1 min-w-0">
                    <div className="flex items-start gap-1">
                      {severityIcon(alert.severity)}
                      <p className="text-xs text-slate-700 font-semibold leading-snug">
                        {alert.alertType}
                      </p>
                    </div>
                    <p className="text-xs text-slate-500 mt-0.5 leading-snug line-clamp-2">
                      {alert.message}
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      {new Date(alert.createdAt).toLocaleString('en-IN', {
                        day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit'
                      })}
                    </p>
                  </div>
                  {alert.status === 'Unread' && (
                    <button
                      onClick={() => acknowledge(alert.alertId)}
                      className="shrink-0 p-1 rounded-lg hover:bg-slate-100 text-slate-400 transition-colors"
                      aria-label="Mark as read"
                    >
                      <X className="w-3.5 h-3.5" />
                    </button>
                  )}
                </div>
              ))
            )}
          </div>
        </div>
      )}
    </div>
  );
};
