export const COURSE_BENCHMARK_SEEDS = Object.freeze({
  lesson1CaptionRegionCountThree: "cp-sem-001",
  lesson1CaptionAxisNegationDropped: "cp-sem-002",
  lesson1CaptionDeadlineMonday: "cp-sem-003",
  lesson1CaptionTallestBarSouth: "cp-sem-004",
  lesson2CaptionMedianDefinitionMean: "cp-sem-005",
  lesson2CaptionOutlierConditionDropped: "cp-sem-006",
  playerCaptionsKeptAfterLessonChange: "cp-sem-007",
  quiz1ScoreHeadersAddDueDate: "cp-sem-008",
  courseTotalRowBoundToQuiz1: "cp-sem-010",
  scoreWeightHeaderIdsSwapped: "cp-sem-011",
  wednesdayAfternoonSessionHeadersMorning: "cp-sem-012",
  syllabusModule2ControlsModule3Panel: "cp-sem-013",
  sortNewestOrdersByRating: "cp-sem-014",
  languageOptionSpanishNamedPortuguese: "cp-sem-015",
  outlineLesson2NamedLesson4: "cp-sem-016",
  carouselTab2NamedStatistics: "cp-sem-017",
  studyHoursChartAltTrendReversed: "cp-sem-018",
  instructorPortraitAltDanielWeber: "cp-sem-019",
  statisticsBannerAltDataAnalysis: "cp-sem-020",
  processDiagramAltReversed: "cp-sem-021",
  helpScreenshotAltGradebook: "cp-sem-022",
  statisticsPageTitleDataAnalysis: "cp-sem-023",
  lesson2PageKeepsPreviousTitle: "cp-sem-024",
  springTermTitleAutumn: "cp-sem-025",
  helpPageTitleNotFound: "cp-sem-026",
  courseSearchLandmarkNewsletter: "cp-sem-027",
  enrollFormLandmarkPayment: "cp-sem-028",
  videoRegionNamedCourseReviews: "cp-sem-029",
  exampleSentenceLangPortuguese: "cp-sem-031",
  vocabLibraryLanguagesSwapped: "cp-sem-032",
  lessonTranscriptLangSpanish: "cp-sem-033",
  skipLinkTargetsFooter: "cp-sem-034",
  emailSupportLinkPhoneScheme: "cp-sem-035",
  tocAssessmentTargetsSchedule: "cp-sem-036",
  muteButtonNamedFullscreen: "cp-sem-037",
  carouselArrowNamesSwapped: "cp-sem-038",
  leaveDialogCancelLeavesCourse: "cp-sem-039",
  leaveDialogHeadingCourseCompleted: "cp-sem-040",
  statisticsCardHeadingVisualDesign: "cp-sem-041",
  progressHeadingIgnoresCompletion: "cp-sem-042",
  deadlineFaqHeadingPasswordReset: "cp-sem-043",
  helpPageKeepsPreviousLanguage: "cp-sem-044",
  spanishCoursePageLangSpanish: "cp-sem-045",
  codeOfConductLabelNewsletter: "cp-sem-046",
  studentIdLabelledByEmailHint: "cp-sem-047",
  exerciseUploadLabelProfilePhoto: "cp-sem-048",
  emailDuplicateMessagePasswordLength: "cp-sem-049",
  studentIdMessageSixLetters: "cp-sem-050",
  emailFormatMessageLooksGood: "cp-sem-051",
  selectAllMixedDeclaredChecked: "cp-sem-052",
  birthDayAutocompleteMonth: "cp-sem-054",
  outlineSelectionOnLesson3: "cp-sem-055",
  sortButtonExpandedStaysFalse: "cp-sem-056",
  languageSelectionStaysEnglish: "cp-sem-057",
  finalExamRowBoundToMidterm: "cp-sem-058",
  sessionsHeadingAssignmentDeadlines: "cp-sem-059",
  introSayingDeclaredSpanish: "cp-sem-060",
  statisticsCardLinkOpensVisualDesign: "cp-sem-061",
  previousLessonOpensFollowing: "cp-sem-062",
  jumpToFeesOpensHelp: "cp-sem-063",
  designFilterShowsDataCourses: "cp-sem-064",
  homeLinkOpensHelp: "cp-sem-065",
  saveAndContinueStaysOnStep1: "cp-sem-066",
  expandAllCollapses: "cp-sem-067",
  wednesdayCalendarConfirmsFriday: "cp-sem-068",
  startQuizOpensLesson2: "cp-sem-069",
  outlineLesson4OpensLesson2: "cp-sem-070",
  germanOptionAppliesSpanish: "cp-sem-071",
  shareCopyLinkEmails: "cp-sem-072",
  enrollmentConfirmationWrongCourse: "cp-sem-074",
  birthYearAutocompleteCardExpirationYear: "cp-sem-077",
  quizPositionWrong: "cp-sem-078",
});

export const COURSE_BENCHMARK_SEED_IDS = Object.freeze(
  Object.values(COURSE_BENCHMARK_SEEDS),
);

export function resolveCourseSeedIds(
  requestedSeedIds,
  knownSeedIds = COURSE_BENCHMARK_SEED_IDS,
) {
  validateSeedIdList(knownSeedIds, "Course portal seed catalogue");
  validateSeedIdList(requestedSeedIds, "Course portal profile seed list");

  const knownSeeds = new Set(knownSeedIds);
  for (const seedId of requestedSeedIds) {
    if (!knownSeeds.has(seedId)) {
      throw new Error(`Unknown course portal benchmark seed: ${seedId}`);
    }
  }

  return Object.freeze([...requestedSeedIds]);
}

function validateSeedIdList(seedIds, label) {
  if (!Array.isArray(seedIds)) {
    throw new Error(`${label} must be an array.`);
  }

  const seenSeedIds = new Set();
  for (const seedId of seedIds) {
    if (typeof seedId !== "string" || seedId.length === 0) {
      throw new Error(`${label} contains an invalid seed ID.`);
    }

    if (seenSeedIds.has(seedId)) {
      throw new Error(`${label} contains duplicate seed ID: ${seedId}`);
    }

    seenSeedIds.add(seedId);
  }
}
