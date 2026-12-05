"use strict";

const varietyDays = {
  "Red Delicious": 147,
  "Golden Delicious": 143,
  Fuji: 165,
  Gala: 140,
  McIntosh: 125,
  Honeycrisp: 160,
};

const calculatorForm = document.querySelector("#calculator-form");
const calculatorFeedback = document.querySelector("#calculator-feedback");
const maturityResult = document.querySelector("#maturity-result");
const quizDialog = document.querySelector("#quiz-dialog");
const quizForm = document.querySelector("#quiz-form");
const questionDateOutput = document.querySelector("#question-date");
const quizFeedback = document.querySelector("#quiz-feedback");
const suggestionsDialog = document.querySelector("#suggestions-dialog");
const quizVarieties = ["Fuji", "Red Delicious", "Golden Delicious"];
let currentBloomDate = null;
function makeUTCDate(year, month, day) {
  const result = new Date(0);
  result.setUTCHours(0, 0, 0, 0);
  result.setUTCFullYear(year, month - 1, day);
  return result;
}

function isValidDate(year, month, day) {
  if (!Number.isInteger(year) || year < 1 || year > 9999) return false;
  if (!Number.isInteger(month) || month < 1 || month > 12) return false;
  if (!Number.isInteger(day) || day < 1) return false;

  const candidate = makeUTCDate(year, month, day);
  return candidate.getUTCFullYear() === year
    && candidate.getUTCMonth() === month - 1
    && candidate.getUTCDate() === day;
}

function addDays(date, days) {
  const result = new Date(date.getTime());
  result.setUTCDate(result.getUTCDate() + days);
  return result;
}

function formatDate(date) {
  return new Intl.DateTimeFormat("en-US", {
    month: "long",
    day: "2-digit",
    year: "numeric",
    timeZone: "UTC",
  }).format(date);
}

function parseQuizDate(value) {
  const match = value.trim().match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/);
  if (!match) return null;

  const [, monthText, dayText, yearText] = match;
  const month = Number(monthText);
  const day = Number(dayText);
  const year = Number(yearText);
  return isValidDate(year, month, day) ? makeUTCDate(year, month, day) : null;
}

calculatorForm.addEventListener("submit", (event) => {
  event.preventDefault();
  calculatorFeedback.textContent = "";

  const formData = new FormData(calculatorForm);
  const variety = formData.get("variety");
  const month = Number(formData.get("month"));
  const day = Number(formData.get("day"));
  const year = Number(formData.get("year"));

  if (!Object.hasOwn(varietyDays, variety)) {
    calculatorFeedback.textContent = "Choose an apple variety.";
    return;
  }

  if (!isValidDate(year, month, day)) {
    calculatorFeedback.textContent = "Enter a valid bloom month, day, and year.";
    return;
  }

  const bloomDate = makeUTCDate(year, month, day);
  maturityResult.textContent = formatDate(addDays(bloomDate, varietyDays[variety]));
});

function newQuestion() {
  const year = new Date().getFullYear();
  const firstDate = makeUTCDate(year, 4, 1);
  const lastDate = makeUTCDate(year, 6, 10);
  const dayRange = Math.round((lastDate - firstDate) / 86_400_000);
  const randomOffset = Math.floor(Math.random() * (dayRange + 1));
  currentBloomDate = addDays(firstDate, randomOffset);
  questionDateOutput.textContent = formatDate(currentBloomDate);
  quizForm.reset();
  document.querySelector("#work-area").value = "";
  quizFeedback.textContent = "";
  document.querySelector("#answer-fuji").focus();
}

document.querySelector("#open-quiz").addEventListener("click", () => {
  newQuestion();
  quizDialog.showModal();
});

document.querySelector("#close-quiz").addEventListener("click", () => {
  quizDialog.close();
});

document.querySelector("#open-suggestions").addEventListener("click", () => {
  suggestionsDialog.showModal();
});

document.querySelector("#close-suggestions").addEventListener("click", () => {
  suggestionsDialog.close();
});

document.querySelector("#next-question").addEventListener("click", newQuestion);

quizForm.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!currentBloomDate) return;

  const results = quizVarieties.map((variety) => {
    const answer = parseQuizDate(quizForm.elements.namedItem(variety).value);
    if (!answer) return `${variety}: enter a valid date in MM/DD/YYYY format.`;

    const correctAnswer = addDays(currentBloomDate, varietyDays[variety]);
    return answer.getTime() === correctAnswer.getTime()
      ? `${variety}: Correct!`
      : `${variety}: Not quite, try again.`;
  });

  quizFeedback.textContent = results.join("\n");
});

const dialog = document.getElementById("rootdialog");

document.getElementById("openBtnroot").addEventListener("click", () => {
  dialog.showModal();
});

document.getElementById("closeBtnroot").addEventListener("click", () => {
  dialog.close();
});
