import React, { useState, useEffect } from 'react';
import { 
  MapPin, 
  Calendar, 
  Phone, 
  HeartHandshake, 
  Navigation, 
  ExternalLink, 
  Clock, 
  Compass,
  ChevronDown,
  ChevronUp
} from 'lucide-react';
import { HealthCampItem, api } from '../services/api';

export const HealthCamps: React.FC = () => {
  const [camps, setCamps] = useState<HealthCampItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [expandedMapCampId, setExpandedMapCampId] = useState<number | null>(null);

  useEffect(() => {
    api.getHealthCamps()
      .then(data => setCamps(data))
      .catch(err => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  const handleOpenGoogleMapsDirections = (camp: HealthCampItem) => {
    const url = camp.directionsUrl || (
      camp.latitude && camp.longitude
        ? `https://www.google.com/maps/dir/?api=1&destination=${camp.latitude},${camp.longitude}`
        : `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(camp.location)}`
    );
    window.open(url, '_blank', 'noopener,noreferrer');
  };

  const toggleMapPreview = (campId: number) => {
    setExpandedMapCampId(prev => (prev === campId ? null : campId));
  };

  const formatDateRange = (startStr: string, endStr: string) => {
    try {
      const s = new Date(startStr);
      const e = new Date(endStr);
      const options: Intl.DateTimeFormatOptions = { month: 'short', day: 'numeric', year: 'numeric' };
      return `${s.toLocaleDateString(undefined, options)} – ${e.toLocaleDateString(undefined, options)}`;
    } catch {
      return `${startStr} to ${endStr}`;
    }
  };

  return (
    <div className="space-y-6 pb-20">
      {/* Header Banner */}
      <div className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <h2 className="text-2xl font-black text-slate-900 flex items-center gap-2">
              <HeartHandshake className="w-7 h-7 text-emerald-600" />
              Upcoming Diabetic Health Camps
            </h2>
            <p className="text-sm font-semibold text-slate-500 mt-1">
              Community screening camps scheduled for upcoming days across Vellore & Katpadi. Free foot neuropathy checkups, HbA1c tests, and eye exams.
            </p>
          </div>
          <span className="bg-emerald-50 text-emerald-800 border border-emerald-200 font-bold px-4 py-2 rounded-2xl text-xs flex items-center gap-1.5 self-start sm:self-auto shrink-0 shadow-sm">
            <Compass className="w-4 h-4 text-emerald-600 animate-spin-slow" />
            Live Google Maps Enabled
          </span>
        </div>
      </div>

      {loading && (
        <div className="text-center py-12">
          <div className="inline-block w-8 h-8 border-4 border-emerald-600 border-t-transparent rounded-full animate-spin"></div>
          <p className="text-sm font-bold text-slate-500 mt-2">Loading upcoming health camps...</p>
        </div>
      )}

      {/* Camp Cards List */}
      <div className="space-y-5">
        {camps.map((camp) => {
          const isMapOpen = expandedMapCampId === camp.campId;
          const mapEmbedUrl = camp.latitude && camp.longitude
            ? `https://maps.google.com/maps?q=${camp.latitude},${camp.longitude}&hl=en&z=15&output=embed`
            : `https://maps.google.com/maps?q=${encodeURIComponent(camp.location)}&hl=en&z=15&output=embed`;

          return (
            <div
              key={camp.campId}
              className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm space-y-4 hover:border-emerald-300 transition-all duration-200"
            >
              {/* Title & Badge */}
              <div className="flex flex-col sm:flex-row sm:items-start justify-between gap-3">
                <div>
                  <div className="flex items-center gap-2 flex-wrap mb-1">
                    <span className="bg-emerald-600 text-white font-extrabold text-[11px] px-2.5 py-0.5 rounded-full uppercase tracking-wider">
                      {camp.upcomingBadge || 'Upcoming'}
                    </span>
                    <span className="bg-amber-100 text-amber-900 font-bold text-[11px] px-2.5 py-0.5 rounded-full">
                      Free Community Screening
                    </span>
                  </div>
                  <h3 className="text-xl font-black text-slate-900 leading-snug">{camp.name}</h3>
                </div>

                {camp.distanceKm !== undefined && (
                  <span className="bg-slate-100 text-slate-800 font-extrabold px-3 py-1.5 rounded-2xl text-xs flex items-center gap-1.5 self-start shrink-0 border border-slate-200">
                    <Navigation className="w-3.5 h-3.5 text-blue-600" /> Approx {camp.distanceKm} km away
                  </span>
                )}
              </div>

              {/* Meta Info: Location, Date, Contact */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 p-3.5 bg-slate-50 rounded-2xl border border-slate-100 text-xs font-semibold">
                <div className="flex items-start gap-2 text-slate-700">
                  <MapPin className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                  <div>
                    <span className="block text-[10px] text-slate-400 font-bold uppercase tracking-wider">Venue Location</span>
                    <span className="font-bold text-slate-900">{camp.location}</span>
                  </div>
                </div>

                <div className="flex items-start gap-2 text-slate-700">
                  <Calendar className="w-4 h-4 text-blue-600 shrink-0 mt-0.5" />
                  <div>
                    <span className="block text-[10px] text-slate-400 font-bold uppercase tracking-wider">Scheduled Dates</span>
                    <span className="font-bold text-slate-900">{formatDateRange(camp.startDate, camp.endDate)}</span>
                  </div>
                </div>

                <div className="flex items-start gap-2 text-slate-700">
                  <Phone className="w-4 h-4 text-purple-600 shrink-0 mt-0.5" />
                  <div>
                    <span className="block text-[10px] text-slate-400 font-bold uppercase tracking-wider">Helpline Contact</span>
                    <span className="font-bold text-slate-900">{camp.contact}</span>
                  </div>
                </div>
              </div>

              {/* Description */}
              <p className="text-sm text-slate-700 font-medium leading-relaxed">
                {camp.description}
              </p>

              {/* Interactive Embedded Google Map (Expandable) */}
              {isMapOpen && (
                <div className="rounded-2xl overflow-hidden border-2 border-emerald-200 shadow-inner mt-3 transition-all duration-300">
                  <div className="bg-slate-100 px-4 py-2 flex items-center justify-between text-xs font-bold text-slate-700 border-b border-slate-200">
                    <span className="flex items-center gap-1.5 text-emerald-800">
                      <MapPin className="w-3.5 h-3.5 text-emerald-600" />
                      Live Google Maps Pin View
                    </span>
                    <button
                      onClick={() => handleOpenGoogleMapsDirections(camp)}
                      className="text-blue-600 hover:text-blue-800 flex items-center gap-1 font-extrabold text-[11px]"
                    >
                      Open in Full Google Maps <ExternalLink className="w-3 h-3" />
                    </button>
                  </div>
                  <iframe
                    title={`Google Map - ${camp.name}`}
                    src={mapEmbedUrl}
                    width="100%"
                    height="260"
                    style={{ border: 0 }}
                    loading="lazy"
                    referrerPolicy="no-referrer-when-downgrade"
                  ></iframe>
                </div>
              )}

              {/* Action Buttons: Directions, Toggle Map, Call Organizer */}
              <div className="flex flex-wrap items-center justify-between gap-3 pt-2 border-t border-slate-100">
                <div className="text-xs font-bold text-slate-500">
                  Organizer: <span className="text-slate-800 font-extrabold">{camp.organizer}</span>
                </div>

                <div className="flex items-center gap-2 flex-wrap">
                  {/* Toggle Embedded Map Button */}
                  <button
                    onClick={() => toggleMapPreview(camp.campId)}
                    className="bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold px-3.5 py-2.5 rounded-xl text-xs flex items-center gap-1.5 transition-all"
                  >
                    <MapPin className="w-4 h-4 text-emerald-600" />
                    {isMapOpen ? 'Hide Map' : 'View on Map'}
                    {isMapOpen ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
                  </button>

                  {/* Call Organizer Button */}
                  <a
                    href={`tel:${camp.contact}`}
                    className="bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold px-3.5 py-2.5 rounded-xl text-xs flex items-center gap-1.5 transition-all"
                  >
                    <Phone className="w-3.5 h-3.5 text-purple-600" />
                    Call
                  </a>

                  {/* Primary Google Maps Navigation Directions Button */}
                  <button
                    onClick={() => handleOpenGoogleMapsDirections(camp)}
                    className="bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white font-black px-4 py-2.5 rounded-xl text-xs flex items-center gap-2 shadow-md hover:shadow-lg transition-all"
                  >
                    <Navigation className="w-4 h-4 text-white fill-white" />
                    Get Directions
                    <ExternalLink className="w-3 h-3 text-emerald-200" />
                  </button>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
