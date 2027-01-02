import { useRef, useState } from "react";
import { useCourseEffect } from "../benchmark/effects.js";
import { COURSE_SUBJECTS } from "../benchmark/subjects.js";
import { AppLink } from "./AppLink.jsx";

const questions = [
  {
    prompt: "Where should the vertical axis of a bar chart start?",
    options: ["At zero", "At the smallest value", "At the largest value"],
    correct: "At zero",
  },
  {
    prompt: "Which measure is most sensitive to an unusually large value?",
    options: ["Median", "Mean", "Mode"],
    correct: "Mean",
  },
  {
    prompt: "What is the median of 2, 4 and 9?",
    options: ["2", "5", "4"],
    correct: "4",
  },
];

export function QuizPage({ onNavigate, fullQuiz }) {
  const [index, setIndex] = useState(0);
  const [saved, setSaved] = useState([]);
  const heading = useRef(null);
  const position = COURSE_SUBJECTS.course.quizPosition;
  const headingOverride = useCourseEffect(position, "text");
  const answered = saved.length > index;
  const complete = saved.length === questions.length;
  const question = questions[index];
  const progress = `Question ${index + 1} of ${questions.length}`;
  const [answer, setAnswer] = useState("");
  const [feedback, setFeedback] = useState("");
  return (
    <>
      <nav aria-label="Breadcrumb" className="breadcrumb">
        <ol>
          <li>
            <AppLink to="/catalog" onNavigate={onNavigate}>Catalogue</AppLink>
          </li>
          <li>
            <AppLink to="/course/data-analysis" onNavigate={onNavigate}>Data Analysis Basics</AppLink>
          </li>
          <li>
            <span aria-current="page">Module 1 quiz</span>
          </li>
        </ol>
      </nav>
      <h1 tabIndex={-1}>Module 1 quiz</h1>
      {fullQuiz ? (
        <h2 tabIndex={-1} ref={heading} data-testid={position.testId}>
          {index === 1 ? headingOverride ?? progress : progress}
        </h2>
      ) : (
        <p className="lead">Question 1 of 3. The quiz takes about ten minutes.</p>
      )}
      {fullQuiz && index === 0 && <p className="lead">The quiz takes about ten minutes.</p>}
      <form
        onSubmit={(event) => {
          event.preventDefault();
          setFeedback(answer ? "Answer saved." : "Choose an answer to continue.");
          if (fullQuiz && answer && !answered) {
            setSaved([...saved, answer]);
          }
        }}
      >
        <fieldset disabled={answered}>
          <legend>{question.prompt}</legend>
          {question.options.map((option, index) => (
            <div key={option}>
              <input
                type="radio"
                id={`quiz-option-${index + 1}`}
                name={fullQuiz ? "quiz-answer" : "quiz-question-1"}
                value={option}
                checked={answer === option}
                onChange={() => setAnswer(option)}
              />
              <label htmlFor={`quiz-option-${index + 1}`}>{option}</label>
            </div>
          ))}
        </fieldset>
        {!answered && <button type="submit">Save answer</button>}
        <p className="form-message">
          {complete
            ? `Quiz complete. Score: ${saved.filter((value, i) => value === questions[i].correct).length} of ${questions.length}.`
            : feedback}
        </p>
        {answered && !complete && (
          <button
            type="button"
            data-testid="quiz-next"
            onClick={() => {
              setIndex(index + 1);
              setAnswer("");
              setFeedback("");
              heading.current.focus();
            }}
          >
            Next question
          </button>
        )}
      </form>
    </>
  );
}
