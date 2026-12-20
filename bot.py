import os
import math
import cmath
import threading
import telebot
from flask import Flask

TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

class AcousticImageProcessor:
    def analyze_voice_image(self, freq_hz: float, amplitude: float):
        spectral_energy = min((freq_hz / 400.0) * amplitude, 1.0)
        tone_type = "متحمس/مستعجل" if spectral_energy > 0.65 else ("هادئ/رزين" if spectral_energy > 0.35 else "منخفض/حزين")
        return {
            "spectral_energy": round(spectral_energy, 3),
            "dominant_freq": freq_hz,
            "tone_label": tone_type
        }

class QuantumHexAnalyzer:
    def __init__(self):
        self.axes = ["intent", "emotion", "context", "urgency", "depth", "formality"]

    def compute_quantum_state(self, text: str, acoustic_data: dict):
        energy = acoustic_data["spectral_energy"]
        raw_magnitudes = [
            0.90 if ("؟" in text or "?" in text or "كيف" in text) else 0.50,
            energy,
            0.80 if len(text.split()) > 4 else 0.45,
            0.95 if any(w in text for w in ["فوراً", "سريع", "الآن", "عاجل"]) else 0.35,
            min(len(text) / 60.0, 1.0),
            0.85 if any(w in text for w in ["حضرتك", "أستاذ", "السلام", "تحية"]) else 0.40
        ]
        norm = math.sqrt(sum(m**2 for m in raw_magnitudes))
        probabilities = {}
        for axis, mag in zip(self.axes, raw_magnitudes):
            phase = (acoustic_data["dominant_freq"] / 500.0) * (math.pi / 4)
            complex_amp = (mag / norm) * cmath.exp(1j * phase)
            probabilities[axis] = round(abs(complex_amp)**2, 3)
        return probabilities

class TriPhaseModulatedGenerator:
    def generate_response(self, text: str, q_probs: dict, acoustic_data: dict):
        if q_probs["intent"] >= 0.25:
            semantic_core = "تم تحليل استفسارك بدقة وتحديد المطلوب."
        else:
            semantic_core = "تم استلام رسالتك وتوثيقها بنجاح."

        if q_probs["urgency"] >= 0.25:
            phase_text = f"⚡ [استجابة فورية]: {semantic_core} سننجز الأمر بأقصى سرعة."
        elif q_probs["formality"] >= 0.22:
            phase_text = f"تحية طيبة وتقدير، {semantic_core} يسعدنا خدمتكم دائماً."
        else:
            phase_text = f"أهلاً بك يا غالي! {semantic_core} أبشر باللي يرضيك."

        reply_pitch = "+12Hz" if acoustic_data["spectral_energy"] > 0.6 else "-5Hz"
        reply_speed = "1.15x" if q_probs["urgency"] >= 0.25 else "1.0x"

        return {
            "reply_text": phase_text,
            "voice_modulation": f"نبرة الرد: {acoustic_data['tone_label']} | التردد: {reply_pitch} | السرعة: {reply_speed}"
        }

ear = AcousticImageProcessor()
brain = QuantumHexAnalyzer()
mouth = TriPhaseModulatedGenerator()

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    incoming_msg = message.text or ""
    freq = 310.0 if "!" in incoming_msg or "سريع" in incoming_msg else 220.0
    amp = 0.85 if len(incoming_msg) > 15 else 0.55

    voice_image = ear.analyze_voice_image(freq_hz=freq, amplitude=amp)
    q_state = brain.compute_quantum_state(incoming_msg, voice_image)
    output = mouth.generate_response(incoming_msg, q_state, voice_image)

    report = (
        f"{output['reply_text']}\n\n"
        f"📊 **تقرير التحليل السداسي الكمي:**\n"
        f"• النية: `{q_state['intent']}` | العاطفة: `{q_state['emotion']}`\n"
        f"• السياق: `{q_state['context']}` | الاستعجال: `{q_state['urgency']}`\n"
        f"• العمق: `{q_state['depth']}` | الرسمية: `{q_state['formality']}`\n\n"
        f"🎙 **{output['voice_modulation']}**"
    )
    bot.reply_to(message, report, parse_mode="Markdown")

@app.route('/')
def home():
    return "Quantum Hex Bot is Running!"

def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
