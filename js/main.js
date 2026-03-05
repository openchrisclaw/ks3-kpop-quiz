import { questionBank } from "./question-bank.js";
import { sendResultsEmail } from "./email.js";

const SUBJECTS = ["english", "maths", "science", "history", "geography"];
const QUESTIONS_PER_SUBJECT = 2;
const TOTAL_QUESTIONS = SUBJECTS.length * QUESTIONS_PER_SUBJECT;

const panels = {
  intro: document.getElementById("intro-screen"),
  quiz: document.getElementById("quiz-screen"),
  results: document.getElementById("results-screen")
};

const introForm = document.getElementById("intro-form");
const quizForm = document.getElementById("quiz-form");
const questionStack = document.getElementById("question-stack");
const playerNameEl = document.getElementById("player-name");
const badgeEl = document.getElementById("quiz-badge");
const resetBtn = document.getElementById("reset-btn");
const submitBtn = document.getElementById("submit-btn");
const anotherBtn = document.getElementById("another-btn");
const scoreEl = document.getElementById("score-value");
const feedbackEl = document.getElementById("score-feedback");
const resultNameEl = document.getElementById("result-name");
const reviewEl = document.getElementById("answer-review");
const emailStatusEl = document.getElementById("email-status");

let learnerName = "";
let currentQuiz = [];

function setPanel(key) {
  Object.values(panels).forEach(panel => panel.classList.remove("active"));
  panels[key].classList.add("active");
}

function sample(array, count) {
  const copy = [...array];
  const picks = [];
  while (picks.length < count && copy.length) {
    const index = Math.floor(Math.random() * copy.length);
    picks.push(copy.splice(index, 1)[0]);
  }
  return picks;
}

function shuffle(array) {
  const arr = [...array];
  for (let i = arr.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

function buildQuizSet() {
  const pulled = SUBJECTS.flatMap(subject => sample(questionBank[subject], QUESTIONS_PER_SUBJECT));
  return shuffle(pulled);
}

function renderQuestion(question, index) {
  const wrapper = document.createElement("article");
  wrapper.className = "question-card";
  wrapper.dataset.questionId = question.id;
  wrapper.innerHTML = `
    <header>
      <span>${question.subject.toUpperCase()}</span>
      <span>Q${index + 1}</span>
    </header>
    <h3>${question.question}</h3>
  `;

  if (question.type === "mcq") {
    const optionsWrap = document.createElement("div");
    optionsWrap.className = "options";
    question.options.forEach(option => {
      const optionId = `${question.id}-${option}`.replace(/[^a-zA-Z0-9-]+/g, "-");
      const label = document.createElement("label");
      label.className = "option";
      label.setAttribute("for", optionId);
      label.innerHTML = `
        <input type="radio" name="${question.id}" id="${optionId}" value="${option}" required />
        <span>${option}</span>
      `;
      optionsWrap.appendChild(label);
    });
    wrapper.appendChild(optionsWrap);
  } else {
    const input = document.createElement("input");
    input.className = "short-answer";
    input.type = "text";
    input.name = question.id;
    input.placeholder = "Type your answer";
    wrapper.appendChild(input);
  }

  questionStack.appendChild(wrapper);
}

function renderQuiz() {
  questionStack.innerHTML = "";
  currentQuiz.forEach((question, idx) => renderQuestion(question, idx));
  badgeEl.textContent = "10-question set live";
}

function evaluateAnswer(question, value) {
  if (value == null || value === "") {
    return false;
  }
  const correct = question.answer;
  if (typeof correct === "number") {
    const numeric = parseFloat(value);
    if (Number.isNaN(numeric)) return false;
    return Math.abs(numeric - correct) < 0.01;
  }
  const normalised = String(value).trim().toLowerCase();
  return normalised === String(correct).trim().toLowerCase();
}

function collectResponses() {
  return currentQuiz.map(question => {
    let value;
    if (question.type === "mcq") {
      const selected = quizForm.querySelector(`input[name="${question.id}"]:checked`);
      value = selected ? selected.value : "";
    } else {
      const input = quizForm.querySelector(`input[name="${question.id}"]`);
      value = input ? input.value : "";
    }
    const isCorrect = evaluateAnswer(question, value);
    return {
      id: question.id,
      subject: question.subject,
      question: question.question,
      given: value,
      correct: question.answer,
      explanation: question.explanation,
      isCorrect
    };
  });
}

function scoreFeedback(score) {
  const ratio = score / TOTAL_QUESTIONS;
  if (ratio === 1) return "Legend status! You aced every track.";
  if (ratio >= 0.8) return "Almost debut-ready—just polish a couple of moves.";
  if (ratio >= 0.6) return "Solid trainee energy. Keep rehearsing.";
  if (ratio >= 0.4) return "You hit some beats—review the tricky bridges.";
  return "Back to the practice room. Run it again!";
}

function renderResults(responses) {
  const score = responses.filter(item => item.isCorrect).length;
  scoreEl.textContent = `${score}/${TOTAL_QUESTIONS}`;
  feedbackEl.textContent = scoreFeedback(score);
  resultNameEl.textContent = learnerName;
  reviewEl.innerHTML = "";

  responses.forEach((item, idx) => {
    const div = document.createElement("div");
    div.className = `answer-item ${item.isCorrect ? "correct" : "incorrect"}`;
    div.innerHTML = `
      <p class="answer-question">${idx + 1}. [${item.subject.toUpperCase()}] ${item.question}</p>
      <p><strong>Your answer:</strong> ${item.given || "(blank)"}</p>
      <p><strong>Correct answer:</strong> ${item.correct}</p>
      ${item.explanation ? `<p class="muted">${item.explanation}</p>` : ""}
    `;
    reviewEl.appendChild(div);
  });

  return score;
}

async function emailResults(responses, score) {
  emailStatusEl.textContent = "Sending set list to Chris…";
  const payload = {
    learnerName,
    score,
    total: TOTAL_QUESTIONS,
    answers: responses
  };
  const result = await sendResultsEmail(payload);
  emailStatusEl.textContent = result.ok
    ? "Email delivered to Chris—nicely done. (FormSubmit must be verified once.)"
    : `Email failed: ${result.error ?? "unknown error"}`;
}

function startQuiz() {
  currentQuiz = buildQuizSet();
  renderQuiz();
  playerNameEl.textContent = learnerName;
  quizForm.reset();
  setPanel("quiz");
}

introForm.addEventListener("submit", event => {
  event.preventDefault();
  const formData = new FormData(introForm);
  const name = formData.get("learner-name").trim();
  if (!name) return;
  learnerName = name;
  startQuiz();
});

resetBtn.addEventListener("click", () => {
  setPanel("intro");
  introForm.reset();
});

quizForm.addEventListener("submit", async event => {
  event.preventDefault();
  submitBtn.disabled = true;
  const responses = collectResponses();
  const unanswered = responses.some(item => item.given === "" || item.given == null);
  if (unanswered) {
    submitBtn.disabled = false;
    alert("Please answer every question before submitting.");
    return;
  }
  const score = renderResults(responses);
  setPanel("results");
  await emailResults(responses, score);
  submitBtn.disabled = false;
});

anotherBtn.addEventListener("click", () => {
  startQuiz();
  setPanel("quiz");
});

// Initialize state
setPanel("intro");
badgeEl.textContent = "Awaiting trainee";
emailStatusEl.textContent = "";
