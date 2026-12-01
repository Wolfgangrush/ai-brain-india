# 🙏 स्वागत है, अधिवक्ता जी — आपका AI Brain यहाँ से शुरू होता है

आपको programmer होने की ज़रूरत नहीं है। Mac खरीदने की ज़रूरत नहीं है। किसी subscription की ज़रूरत नहीं है। आपको बस एक Windows laptop या Mac, setup के लिए internet, और 30 मिनट चाहिए।

अगर आप copy-paste कर सकते हैं, तो आप इसे चला सकते हैं।

> **English:** [GETTING_STARTED.md](GETTING_STARTED.md)
> **Marathi (मराठी):** [GETTING_STARTED_MARATHI.md](GETTING_STARTED_MARATHI.md)
> **Windows install:** [WINDOWS_INSTALL.md](WINDOWS_INSTALL.md)
> **Mac install:** [MAC_INSTALL.md](MAC_INSTALL.md)
> **AI model जोड़ें:** [MODEL_SETUP.md](MODEL_SETUP.md)

---

## ✨ यह क्या है, एक paragraph में

एक मुफ़्त tool जो आपके laptop को एक छोटा निजी legal office assistant बना देता है। यह आपके सभी matters याद रखता है (हर case file, हर party, हर order, हर hearing की तारीख़)। यह भारतीय legal citations parse करता है (AIR · SCC · SCC OnLine)। यह बताता है कि किस court का jurisdiction क्या है। यह BCI Rule 36 के risks flag करता है (ताकि अनजाने में solicitation न हो)। यह **आपके अपने computer पर** चलता है — open-source (MIT licensed) है और आप अपना सारा data खुद control करते हैं।

## 💛 भारत के solo अधिवक्ताओं के लिए यह क्यों ज़रूरी है

बड़ी firms के पास citations जाँचने, matters संभालने, और replies draft करने के लिए associates की टीम होती है। आपके पास नहीं है। यह आपका second brain है।

- **कम भूलेंगे।** महीनों पुराने matter का context तुरंत वापस आ जाता है।
- **कम deadlines छूटेंगी।** Hearing dates और limitation periods track होते हैं।
- **BCI Rule 36 से सुरक्षित रहेंगे।** कुछ भी publish करने से पहले built-in firewall भाषा की जाँच करता है।
- **पैसे बचेंगे।** Manupatra ₹15,000+/वर्ष है। यह ₹0 है।
- **आपका data आपके पास रहता है।** आपके matters, drafts और memory आपके laptop में `~/.aibrain-india/` में रहते हैं।
- **आगे बढ़ने की गुंजाइश।** Multi-advocate firm mode भविष्य के release (v0.2+) के लिए प्रस्तावित है; यह release solo practice पर केंद्रित है।

## 🧠 अंदर क्या है (सरल भाषा में)

मान लीजिए आपके terminal में 7 specialists रहते हैं:

1. **The Receptionist (brain)** — आपकी बात सुनता है, समझता है कि किसकी ज़रूरत है (citation check? court lookup? deadline calculation?), और सही specialist को बुलाता है। आपको commands रटने की ज़रूरत नहीं।
2. **The Citation Clerk** — AIR 1973 SC 1461 और अन्य भारतीय citation formats (AIR · SCC · SCC OnLine) पहचानता है और वैधता बताता है।
3. **The Court Registrar** — courts की जानकारी रखता है — jurisdiction, procedural codes, और subject-matter rules बताता है।
4. **The Matter Manager** — आपकी सक्रिय case files (parties, prayers, hearings, orders, drafts) संभालता है।
5. **The Drafting Assistant** — drafting के लिए संरचना और checklist देता है (अलग optional plugins से भी जुड़ता है)।
6. **The Compliance Officer** — BCI Rule 36 (no soliciting, no advertising), DPDP Act compliance, और ethics flags जाँचता है।
7. **The Deadline Tracker** — Limitation Act 1963 के आधार पर limitation periods और deadlines की गणना करता है।

आपको केवल Receptionist से बात करनी है। बाकी काम वह पीछे से कर देता है।

## 🚀 आपके पहले 30 मिनट (Quick Start)

### Step 1 — Python install करें (एक बार, 5 मिनट)
- **Mac:** [MAC_INSTALL.md](MAC_INSTALL.md)
- **Windows:** [WINDOWS_INSTALL.md](WINDOWS_INSTALL.md)

### Step 2 — AI Brain India install करें (एक command)

Terminal (Mac) या PowerShell (Windows) में चलाएँ:

```bash
pip install git+https://github.com/Wolfgangrush/ai-brain-india.git
```

### Step 3 — AI brain जोड़ें

सही option चुनने के लिए [MODEL_SETUP.md](MODEL_SETUP.md) देखें:

| विकल्प | खर्च | Privacy | किसके लिए बेहतर |
|---|---|---|---|
| 🥇 **Local model (Ollama + Qwen3)** | ₹0 हमेशा | 🟢 On-device — कुछ भी laptop से बाहर नहीं जाता | **Client matters के लिए उपयुक्त** |
| 🥈 **DeepSeek API** | ~₹80-200/माह | ⚠️ Training opt-out ज़रूरी (MODEL_SETUP.md देखें) | Drafting templates · अध्ययन (non-client काम) |
| 🥉 **Claude API / Gemini API** | ~₹1500-5000/माह | 🟢 मज़बूत (enterprise/paid tier) | Heavy daily उपयोग (client consent व DPA के साथ) |

### Step 4 — पहली बातचीत

```bash
aibrain-india
```

फिर इन्हें आज़माएँ:
```text
aibrain-india reception
aibrain-india ask "validate AIR 1973 SC 1461"
aibrain-india ask "limitation for HC appeal, decree dated 12-01-2026"
aibrain-india chat
```

## 🛡️ Privacy की सच्ची बात

- **आपका local data:** आपके matters, drafts, और settings आपके laptop पर `~/.aibrain-india/` (Mac/Linux) या `C:\Users\<you>\.aibrain-india\` (Windows) में रहते हैं।
- **Cloud AI:** यदि आप cloud API (DeepSeek · Claude · Gemini) इस्तेमाल करते हैं, तो queries आपके चुने हुए vendor के servers पर जाती हैं (हालाँकि cloud path से पहले built-in Pseudonymisation Gateway चलाया जाता है)।
- **Client confidentiality के लिए:** **Local Ollama** (`aibrain-india connect-local`) इस्तेमाल करें ताकि कुछ भी laptop से बाहर न जाए।

## 📁 आपका data कहाँ रहता है

```text
~/.aibrain-india/
├── palace/         ← सभी matter / client / citation memory
├── config.json     ← आपकी settings (AI provider आदि)
└── people_map.json ← clients/parties के लिए optional aliases
```

## 🆘 अगर कुछ काम न करे

1. चलाकर जाँचें: `aibrain-india doctor`
2. GitHub issues: https://github.com/Wolfgangrush/ai-brain-india/issues

---

**License:** MIT (MemPalace upstream से)। **Disclaimer:** यह tool आपकी practice को व्यवस्थित करने में मदद करता है। यह कानूनी सलाह नहीं देता और आपके professional judgment का विकल्प नहीं है। Bar Council Rule 36 और DPDP compliance की ज़िम्मेदारी आपकी है।
