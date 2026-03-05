const FORM_ENDPOINT = "https://formsubmit.co/ajax/chris.haynes@gmail.com";
const SUBJECT = "KS3 Galaxy Quiz submission";

export async function sendResultsEmail({ learnerName, score, total, answers }) {
  const lines = [
    `Learner: ${learnerName}`,
    `Score: ${score}/${total}`,
    "",
    "Responses:",
    ...answers.map((item, index) => {
      const header = `${index + 1}. [${item.subject.toUpperCase()}] ${item.question}`;
      const given = `• Answered: ${item.given || "(blank)"}`;
      const correct = `• Correct: ${item.correct}`;
      return `${header}\n${given}\n${correct}`;
    })
  ].join("\n");

  try {
    const response = await fetch(FORM_ENDPOINT, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json"
      },
      body: JSON.stringify({
        _subject: SUBJECT,
        name: learnerName,
        message: lines
      })
    });

    if (!response.ok) {
      throw new Error(`Email failed with status ${response.status}`);
    }
    return { ok: true };
  } catch (error) {
    console.error("Email send error", error);
    return { ok: false, error: error.message };
  }
}
