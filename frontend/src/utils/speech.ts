export const speakText = (text: string) => {
  if (!('speechSynthesis' in window)) {
    alert("Text-to-speech is not supported on this browser.");
    return;
  }
  window.speechSynthesis.cancel(); // Stop any ongoing speech
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.rate = 0.9; // Slightly slower, clearer speech for seniors
  utterance.pitch = 1.0;
  window.speechSynthesis.speak(utterance);
};
