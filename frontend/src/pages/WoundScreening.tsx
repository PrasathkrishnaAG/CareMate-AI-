import React, { useState, useEffect } from 'react';
import { 
  Camera, 
  Upload, 
  AlertTriangle, 
  CheckCircle, 
  Info, 
  History, 
  ShieldAlert, 
  Loader2,
  Sparkles
} from 'lucide-react';
import { WoundScreeningResult, api } from '../services/api';

interface WoundScreeningProps {
  patientId: number;
}

export const WoundScreening: React.FC<WoundScreeningProps> = ({ patientId }) => {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const [notes, setNotes] = useState('');
  const [analyzing, setAnalyzing] = useState(false);
  const [currentResult, setCurrentResult] = useState<WoundScreeningResult | null>(null);
  const [history, setHistory] = useState<WoundScreeningResult[]>([]);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  const fetchHistory = async () => {
    try {
      const data = await api.getWoundHistory(patientId);
      setHistory(data);
    } catch (e) {
      console.error(e);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, [patientId]);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      setSelectedFile(file);
      setPreviewUrl(URL.createObjectURL(file));
      setErrorMessage(null);
      setCurrentResult(null);
    }
  };

  const handleAnalyze = async () => {
    if (!selectedFile) {
      setErrorMessage("Please select or capture a wound photograph first.");
      return;
    }

    setAnalyzing(true);
    setErrorMessage(null);
    try {
      const result = await api.uploadWoundImage(patientId, selectedFile, notes);
      setCurrentResult(result);
      fetchHistory();
    } catch (err: any) {
      setErrorMessage(err.message || "Failed to analyze wound image.");
    } finally {
      setAnalyzing(false);
    }
  };

  const getUrgencyBadge = (level: string) => {
    switch (level) {
      case 'Critical':
      case 'High':
        return 'bg-red-600 text-white';
      case 'Moderate':
        return 'bg-amber-500 text-white';
      default:
        return 'bg-emerald-600 text-white';
    }
  };

  return (
    <div className="space-y-6 pb-20">
      {/* Header Info */}
      <div className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm">
        <h2 className="text-2xl font-black text-slate-900 flex items-center gap-2">
          <Camera className="w-7 h-7 text-emerald-600" />
          AI-Assisted Diabetic Wound Screening
        </h2>
        <p className="text-base text-slate-600 mt-1 font-medium">
          Screen skin redness, calluses, or foot sores against our reference diabetic ulcer dataset for early preventive detection.
        </p>
      </div>

      {/* Upload & Screening Card */}
      <div className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm space-y-5">
        <div className="border-2 border-dashed border-slate-300 rounded-3xl p-6 text-center hover:border-emerald-500 transition-all bg-slate-50">
          {previewUrl ? (
            <div className="space-y-4">
              <img
                src={previewUrl}
                alt="Selected wound preview"
                className="max-h-64 mx-auto rounded-2xl shadow-md object-cover"
              />
              <div className="flex justify-center gap-3">
                <label className="cursor-pointer bg-slate-200 hover:bg-slate-300 text-slate-800 font-bold px-4 py-2 rounded-xl text-sm transition-all">
                  Change Image
                  <input
                    type="file"
                    accept="image/*"
                    capture="environment"
                    className="hidden"
                    onChange={handleFileChange}
                  />
                </label>
              </div>
            </div>
          ) : (
            <label className="cursor-pointer flex flex-col items-center justify-center gap-3 py-6">
              <div className="w-16 h-16 rounded-full bg-emerald-100 text-emerald-700 flex items-center justify-center">
                <Camera className="w-8 h-8" />
              </div>
              <div>
                <span className="text-lg font-black text-emerald-700 block">Take Photo or Choose Image</span>
                <span className="text-xs text-slate-500 font-semibold">Supported: JPG, PNG, WEBP</span>
              </div>
              <input
                type="file"
                accept="image/*"
                capture="environment"
                className="hidden"
                onChange={handleFileChange}
              />
            </label>
          )}
        </div>

        {/* Optional Notes */}
        <div>
          <label className="block text-sm font-bold text-slate-700 mb-1">
            Additional Observations (Optional)
          </label>
          <input
            type="text"
            placeholder="e.g. Mild tenderness on right heel, noticed 2 days ago"
            value={notes}
            onChange={(e) => setNotes(e.target.value)}
            className="w-full px-4 py-3 rounded-2xl border border-slate-300 focus:border-emerald-600 text-sm font-medium"
          />
        </div>

        {errorMessage && (
          <div className="bg-red-50 text-red-700 p-4 rounded-2xl border border-red-200 flex items-center gap-3 text-sm font-semibold">
            <AlertTriangle className="w-5 h-5 shrink-0" />
            <span>{errorMessage}</span>
          </div>
        )}

        <button
          disabled={!selectedFile || analyzing}
          onClick={handleAnalyze}
          className="w-full bg-emerald-600 hover:bg-emerald-700 active:scale-98 disabled:opacity-50 text-white font-black text-lg py-4 rounded-2xl shadow-md transition-all flex items-center justify-center gap-2"
        >
          {analyzing ? (
            <>
              <Loader2 className="w-6 h-6 animate-spin" />
              Processing Image with Vision Engine...
            </>
          ) : (
            <>
              <Sparkles className="w-6 h-6" /> Run AI Screening & Retrieval
            </>
          )}
        </button>
      </div>

      {/* Screening Analysis Result */}
      {currentResult && (
        <div className="bg-white p-6 rounded-3xl border-2 border-slate-300 shadow-md space-y-5">
          <div className="flex items-start justify-between gap-4 flex-wrap">
            <div>
              <span className="text-xs font-bold uppercase tracking-wider text-slate-400">
                Screening Result
              </span>
              <h3 className="text-2xl font-black text-slate-900 mt-1">
                {currentResult.predictedClass}
              </h3>
            </div>
            <span
              className={`px-4 py-2 rounded-2xl font-black text-sm uppercase tracking-wide flex items-center gap-2 shadow-sm ${getUrgencyBadge(
                currentResult.urgencyLevel
              )}`}
            >
              <ShieldAlert className="w-5 h-5" />
              {currentResult.urgencyLevel} Urgency
            </span>
          </div>

          {/* Quality Assessment Card */}
          {currentResult.qualityCheck && (
            <div className="bg-slate-50 p-4 rounded-2xl border border-slate-200 flex items-center justify-between text-xs font-semibold text-slate-600">
              <span className="flex items-center gap-1.5">
                <CheckCircle className="w-4 h-4 text-emerald-600" />
                {currentResult.qualityCheck.message}
              </span>
              <span className="text-slate-500">
                Confidence: {Math.round(currentResult.confidenceScore * 100)}%
              </span>
            </div>
          )}

          {/* Clinical Findings & Recommendations */}
          <div className="bg-emerald-50/70 border border-emerald-200 p-5 rounded-2xl text-slate-800 text-sm space-y-2">
            <h4 className="font-bold text-emerald-900 flex items-center gap-1.5">
              <Info className="w-4 h-4" /> Assessment Summary & Actions:
            </h4>
            <p className="leading-relaxed font-medium">
              {currentResult.screeningResult}
            </p>
          </div>

          {/* Retrieved Reference Dataset Matches */}
          {currentResult.referenceMatches && currentResult.referenceMatches.length > 0 && (
            <div>
              <h4 className="font-bold text-slate-900 text-sm uppercase tracking-wider mb-3">
                Curated Dataset Reference Matches:
              </h4>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
                {currentResult.referenceMatches.map((match) => (
                  <div
                    key={match.referenceId}
                    className="bg-slate-50 p-4 rounded-2xl border border-slate-200 text-xs space-y-2"
                  >
                    <div className="flex justify-between items-center font-bold">
                      <span className="text-slate-900">{match.category}</span>
                      <span className="text-emerald-700 bg-emerald-100 px-2 py-0.5 rounded-lg">
                        {Math.round(match.similarityScore * 100)}% match
                      </span>
                    </div>
                    <p className="text-slate-600 line-clamp-3">{match.description}</p>
                    <div className="text-slate-500 italic text-[11px] pt-1 border-t border-slate-200">
                      Action: {match.recommendedActions}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Mandatory Medical Safety Disclaimer */}
          <div className="bg-amber-50 border border-amber-200 p-4 rounded-2xl text-amber-900 text-xs flex items-start gap-2">
            <AlertTriangle className="w-5 h-5 text-amber-600 shrink-0 mt-0.5" />
            <p className="font-medium">
              <strong>Medical Disclaimer:</strong> {currentResult.clinicalDisclaimer} If you notice spreading redness, warmth, pus, or fever, contact your doctor or visit a diabetic foot clinic immediately.
            </p>
          </div>
        </div>
      )}

      {/* Historical Screenings */}
      {history.length > 0 && (
        <div className="bg-white p-6 rounded-3xl border-2 border-slate-200 shadow-sm space-y-4">
          <h3 className="text-xl font-black text-slate-900 flex items-center gap-2">
            <History className="w-6 h-6 text-slate-600" />
            Screening History
          </h3>
          <div className="space-y-3">
            {history.map((item) => (
              <div
                key={item.screeningId}
                className="p-4 rounded-2xl border border-slate-200 flex items-center justify-between gap-4 text-sm"
              >
                <div>
                  <h4 className="font-bold text-slate-900">{item.predictedClass}</h4>
                  <p className="text-xs text-slate-500">
                    {new Date(item.screeningDate).toLocaleDateString()} at{' '}
                    {new Date(item.screeningDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </p>
                  {item.notes && <p className="text-xs text-slate-600 mt-1 italic">"{item.notes}"</p>}
                </div>
                <span
                  className={`px-3 py-1 rounded-xl text-xs font-bold ${getUrgencyBadge(
                    item.urgencyLevel
                  )}`}
                >
                  {item.urgencyLevel}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
