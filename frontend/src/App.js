// frontend/src/App.js
import React, { useEffect, useRef, useState } from "react";
import "./App.css";

const BACKEND_CHAT = "http://localhost:7000/ask";

function FriendlyBubble({ msg }) {
  return <div className={`bubble ${msg.sender}`}>{msg.text}</div>;
}

function FAQItem({ q, a }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="faq-item">
      <button className="faq-q" onClick={() => setOpen(!open)}>
        {q} <span className="caret">{open ? "−" : "+"}</span>
      </button>
      {open && <div className="faq-a">{a}</div>}
    </div>
  );
}

export default function App() {
  // ❌ removed theme state — always light
  const [messages, setMessages] = useState([
    { sender: "bot", text: "Hi! I'm HealthAid 😊 Ask me about symptoms, prevention or vaccines." },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const [showQueryForm, setShowQueryForm] = useState(false);
  const [anonymous, setAnonymous] = useState(false);

  const scrollRef = useRef();

  const FAQS = [
    {
      q: "How do I know if I should see a doctor or just rest at home?",
      a: "If symptoms are mild like slight fever or fatigue, rest and fluids may be enough. But if you have high fever, difficulty breathing, rashes, severe vomiting, or symptoms lasting more than 2–3 days, it's safest to seek medical care."
    },
    {
      q: "How can I boost my immunity naturally?",
      a: "Get proper sleep, drink enough water, include fruits & vegetables in your meals, and avoid excessive junk food. Regular physical activity and reducing stress can also support a strong immune system."
    },
    {
      q: "What should I keep in a basic home medical kit?",
      a: "Keep fever medicine (paracetamol), ORS packets, band-aids, thermometer, antiseptic liquid, cotton, clean gauze, and any personal prescribed medications. Replace expired items regularly."
    },
    {
      q: "How can I prevent common infections?",
      a: "Wash hands frequently, avoid touching your face with unwashed hands, cover your mouth when coughing, keep living spaces clean, and avoid sharing personal items like bottles or towels."
    },
    {
      q: "Why is hydration important when I'm sick?",
      a: "During fever or infection, the body loses fluids faster than usual. Drinking water, soups, or ORS helps maintain electrolytes, supports faster recovery, and prevents weakness or dehydration."
    },
    {
      q: "How do I care for a sick family member at home?",
      a: "Keep their room well-ventilated, remind them to drink fluids, check temperature regularly, and ensure they rest. If symptoms worsen or breathing issues appear, contact a medical professional promptly."
    }
  ];

  useEffect(() => {
    scrollRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const checkShortcuts = (text) => {
    const msg = text.toLowerCase();

    if (msg.includes("home care")) {
      return "Home Care Tips:\n• Drink fluids 💧\n• Rest properly 🛌\n• Eat light meals 🍲\n• Monitor fever\n• If severe → visit clinic.";
    }

    if (msg.includes("prevention")) {
      return "Prevention Tips:\n• Wash hands 🧼\n• Prevent mosquito breeding 🦟\n• Keep surroundings clean 🧹\n• Get vaccines on time 💉";
    }

    if (msg.includes("mmr schedule") ) {
      return "MMR protects against Measles, Mumps, Rubella.\nSchedule:\n• 1st dose: 9-12 months\n• 2nd dose: 15-18 months\nAdults who missed: single dose advised.";
    }

    if (msg.includes("vaccine") || msg.includes("vaccinated") || msg.includes("vaccination")) {
    return "Find vaccination centers near you:\n• https://www.cowin.gov.in\n• Aarogya Setu App 📱\nTell me your *city*, I’ll guide further!";
    }

    const cityReplies = {
      mumbai: "Check BMC hospitals & UPHCs. Slots via CoWIN, some allow walk-ins.",
      delhi: "Visit Mohalla Clinics or Govt Hospitals. Book using CoWIN app.",
      chennai: "GCC Health Centers & UPHCs provide vaccination. Walk-in tokens possible.",
    };
    for (const city in cityReplies) {
      if (msg.includes(city)) return cityReplies[city];
    }

    return null;
  };

  const sendMessage = async (text = input) => {
    if (!text.trim()) return;
    const userMsg = { sender: "user", text };
    setMessages((m) => [...m, userMsg]);
    setInput("");
    setLoading(true);

    const shortcut = checkShortcuts(text);
    if (shortcut) {
      setMessages((m) => [...m, { sender: "bot", text: shortcut }]);
      setLoading(false);
      return;
    }

    try {
      const res = await fetch(BACKEND_CHAT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: text }),
      });
      const data = await res.json();
      setMessages((m) => [...m, { sender: "bot", text: data.response || "I don't have info on that 😢" }]);
    } catch {
      setMessages((m) => [...m, { sender: "bot", text: "Server unreachable 😢" }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="site">
      <header className="site-header">
        <div className="brand">
          <div className="logo">🏥</div>
          <div>
            <h1>AI-Driven Public Health Chatbot</h1>
            <div className="tag">Disease awareness • Prevention • Vaccines</div>
          </div>
        </div>
      </header>

      <main className="main-grid">
        <aside className="left-col">
          <div className="panel">
            <h3>About</h3>
            <p>HealthAid spreads awareness on disease symptoms and vaccination guidance.</p>
          </div>

          <div className="panel quicks">
            <h3>Quick Actions</h3>
            <button onClick={() => sendMessage("dengue symptoms")}>Dengue Symptoms</button>
            <button onClick={() => sendMessage("malaria prevention")}>Malaria Prevention</button>
            <button onClick={() => sendMessage("mmr schedule")}>MMR Schedule</button>
            {/* ✅ removed Raise Query from here */}
          </div>
        </aside>

        <section className="center-col">
          <h2>Chat with HealthAid</h2>

          <div className="chat-window">
            {messages.map((m, i) => <FriendlyBubble key={i} msg={m} />)}
            <div ref={scrollRef} />
          </div>

          <div className="composer">
            <input value={input} onChange={(e) => setInput(e.target.value)} placeholder="Ask something..." />
            <button onClick={() => sendMessage()} disabled={loading}>{loading ? "..." : "Send"}</button>
          </div>

          <div className="help-row">
            <button onClick={() => sendMessage("Where can I get vaccinated?")}>Find vaccine centers</button>
            <button onClick={() => sendMessage("home care tips")}>Home care tips</button>
            <button onClick={() => sendMessage("prevention tips")}>Prevention tips</button>
          </div>
        </section>

        <aside className="right-col">
          <div className="panel resources">
            <h3>FAQ</h3>
            {FAQS.map((f, i) => <FAQItem key={i} q={f.q} a={f.a} />)}

            {/* ✅ Raise Query now here */}
            <button className="raise-query-btn" onClick={() => setShowQueryForm(true)}>
              Raise a Query
            </button>
          </div>
        </aside>
      </main>

      {showQueryForm && (
        <div className="modal">
          <div className="modal-card">
            <h3>Raise a Health Query</h3>
            <form onSubmit={() => setShowQueryForm(false)}>
              {!anonymous && (<>
                <label>Name (optional)</label>
                <input />
                <label>Email (optional)</label>
                <input type="email" />
                <label>Phone (optional)</label>
                <input />
              </>)}

              <label>Your Query</label>
              <textarea rows="3" required />

              <label>
                <input type="checkbox" checked={anonymous} onChange={() => setAnonymous(!anonymous)} />
                Stay Anonymous
              </label>

              <div className="modal-actions">
                <button className="ghost" type="button" onClick={() => setShowQueryForm(false)}>Cancel</button>
                <button type="submit">Submit</button>
              </div>
            </form>
          </div>
        </div>
      )}

      <footer className="site-footer">Awareness only — not medical diagnosis.</footer>
    </div>
  );
}
