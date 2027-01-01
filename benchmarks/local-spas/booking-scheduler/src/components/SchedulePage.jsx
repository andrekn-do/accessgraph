import { useState } from "react";
import { getBookingEffect } from "../benchmark/effects.js";
import { BOOKING_SUBJECTS } from "../benchmark/subjects.js";
import { ALTERNATE_FIXTURE_DATE, FIXTURE_DATE } from "../data/fixtures.js";
import { formatFixtureDate } from "../state/bookingStore.js";
import { BOOKING_ROUTES } from "../utils/routes.js";
import { BookingSummary } from "./BookingSummary.jsx";
import { SlotList } from "./SlotList.jsx";
import { StepProgress } from "./StepProgress.jsx";
import { WorkflowLink } from "./WorkflowLink.jsx";

function describeSlot({ date, time }) {
  const [day] = formatFixtureDate(date).split(",");
  return `${day}, ${time}`;
}

export function SchedulePage({
  benchmarkEffects = {},
  previousSlotHeading = false,
  selectedService,
  selectedDate,
  selectedSlotTime,
  slots,
  stepStates,
  onNavigate,
  onDateChange,
  onSelectSlot,
  onContinueToDetails,
}) {
  const showSlots = slots.length > 0;
  const [previousSlot, setPreviousSlot] = useState(null);
  const selectedSlot = previousSlotHeading && selectedSlotTime
    ? { date: selectedDate, time: selectedSlotTime }
    : null;

  function changeDate(nextDate) {
    if (previousSlotHeading && nextDate !== selectedDate) {
      // Only a date change that displaces a selection has a previous time.
      setPreviousSlot(selectedSlot);
    }
    onDateChange(nextDate);
  }

  let replacementHeading;
  if (previousSlot && !selectedSlotTime) {
    const clean = `Choose a new time (previously ${describeSlot(previousSlot)})`;
    const target =
      selectedService.id === "svc-consultation" &&
      previousSlot.date === FIXTURE_DATE &&
      previousSlot.time === "09:00" &&
      selectedDate === ALTERNATE_FIXTURE_DATE;
    replacementHeading = target
      ? getBookingEffect(
          benchmarkEffects,
          BOOKING_SUBJECTS.schedule.previousSlotHeading.id,
          "text",
          clean,
        )
      : clean;
  }

  const dateLabel = getBookingEffect(
    benchmarkEffects,
    BOOKING_SUBJECTS.schedule.date.id,
    "labelText",
    "Appointment date",
  );
  const continueButtonText = getBookingEffect(
    benchmarkEffects,
    BOOKING_SUBJECTS.schedule.continueButton.id,
    "text",
    "Continue to details",
  );
  const continueButton = selectedSlotTime ? (
    <button
      type="button"
      className="primary-action schedule-continue"
      data-testid="continue-to-details"
      onClick={onContinueToDetails}
    >
      {continueButtonText}
    </button>
  ) : null;

  return (
    <div className="route-layout route-layout-with-aside">
      <section className="schedule-section" aria-labelledby="schedule-heading">
        <StepProgress
          benchmarkEffects={benchmarkEffects}
          currentStep="schedule"
          stepStates={stepStates}
          onNavigate={onNavigate}
        />

        <WorkflowLink
          className="workflow-back-link"
          data-testid="back-to-services"
          to={BOOKING_ROUTES.services}
          onNavigate={onNavigate}
        >
          Back to services
        </WorkflowLink>

        <div className="section-heading">
          <h2 id="schedule-heading">Choose a date and time</h2>
          <p>
            This baseline slice exposes deterministic fixture dates with mixed
            slot availability.
          </p>
        </div>

        <div className="date-field">
          <label htmlFor="booking-date">
            {selectedSlot ? `${dateLabel} (selected ${describeSlot(selectedSlot)})` : dateLabel}
          </label>
          <input
            id="booking-date"
            type="date"
            min={FIXTURE_DATE}
            max={ALTERNATE_FIXTURE_DATE}
            step="2"
            value={selectedDate}
            aria-describedby="booking-date-help"
            data-testid="schedule-date-input"
            onChange={(event) => changeDate(event.target.value)}
          />
          <p id="booking-date-help" className="field-help">
            Supported fixture dates: {formatFixtureDate(FIXTURE_DATE)} and{" "}
            {formatFixtureDate(ALTERNATE_FIXTURE_DATE)}.
          </p>
        </div>

        {showSlots ? (
          <SlotList
            benchmarkEffects={benchmarkEffects}
            replacementHeading={replacementHeading}
            selectedDate={selectedDate}
            headingDate={selectedDate}
            slots={slots}
            selectedSlotTime={selectedSlotTime}
            onSelectSlot={onSelectSlot}
          />
        ) : (
          <p className="empty-slot-prompt" data-testid="slot-empty-prompt">
            Choose a supported fixture date to show appointment times.
          </p>
        )}

        {continueButton}
      </section>

      <aside className="route-aside" aria-label="Current booking summary">
        <BookingSummary
          selectedService={selectedService}
          selectedDate={selectedDate}
          selectedSlotTime={selectedSlotTime}
        />
      </aside>
    </div>
  );
}
