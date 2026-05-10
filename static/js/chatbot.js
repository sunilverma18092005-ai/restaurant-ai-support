// Chatbot UI: typing indicator, timestamps, quick replies, and floating support widget.
function chatAddMessage(container, text, sender = "bot", timestamp = "now") {
  const bubble = document.createElement("div");
  bubble.className = `chat-bubble ${sender}`;
  bubble.innerHTML = `${text}<span>${timestamp}</span>`;
  container.appendChild(bubble);
  container.scrollTop = container.scrollHeight;
  return bubble;
}

function chatTyping(container) {
  const bubble = document.createElement("div");
  bubble.className = "chat-bubble bot";
  bubble.innerHTML = `<span class="typing"><i></i><i></i><i></i></span>`;
  container.appendChild(bubble);
  container.scrollTop = container.scrollHeight;
  return bubble;
}

async function chatReply(message) {
  const response = await fetch("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  });
  return response.json();
}

function setupChatForm(formSelector, inputSelector, logSelector) {
  const form = document.querySelector(formSelector);
  const input = document.querySelector(inputSelector);
  const log = document.querySelector(logSelector);
  if (!form || !input || !log) return;
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const text = input.value.trim();
    if (!text) return;
    chatAddMessage(log, text, "user", new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }));
    input.value = "";
    const loader = chatTyping(log);
    try {
      const data = await chatReply(text);
      setTimeout(() => {
        loader.remove();
        chatAddMessage(log, data.reply, "bot", data.timestamp || "now");
      }, 520);
    } catch (error) {
      loader.remove();
      chatAddMessage(log, "The AI host cannot connect right now. Please try again.", "bot");
    }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  const fab = document.querySelector("#chatFab");
  const widget = document.querySelector("#chatWidget");
  fab?.addEventListener("click", () => widget?.classList.toggle("open"));
  setupChatForm("#floatingChatForm", "#floatingChatInput", "#floatingChatLog");
  setupChatForm("#supportChatForm", "#supportChatInput", "#supportChatLog");
  document.querySelectorAll("[data-chat-prompt]").forEach((chip) => {
    chip.addEventListener("click", () => {
      const input = document.querySelector("#supportChatInput");
      const form = document.querySelector("#supportChatForm");
      if (!input || !form) return;
      input.value = chip.dataset.chatPrompt;
      form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    });
  });
});
