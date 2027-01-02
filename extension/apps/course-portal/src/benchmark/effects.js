import { createContext, useContext } from "react";
import {
  COURSE_BENCHMARK_SEEDS,
  COURSE_BENCHMARK_SEED_IDS,
  resolveCourseSeedIds,
} from "./seeds.js";
import { COURSE_SUBJECT_LIST, COURSE_SUBJECTS } from "./subjects.js";

const S = COURSE_BENCHMARK_SEEDS;
const T = COURSE_SUBJECTS;

function effect(seedId, subject, property, value) {
  return Object.freeze({ seedId, subjectId: subject.id, property, value });
}

export const COURSE_EFFECTS = Object.freeze([
  effect(S.lesson1CaptionRegionCountThree, T.lesson.lesson1CaptionTrack, "src", "/media/captions/lesson-1.en.r1.vtt"),
  effect(S.lesson1CaptionAxisNegationDropped, T.lesson.lesson1CaptionTrack, "src", "/media/captions/lesson-1.en.r2.vtt"),
  effect(S.lesson1CaptionDeadlineMonday, T.lesson.lesson1CaptionTrack, "src", "/media/captions/lesson-1.en.r3.vtt"),
  effect(S.lesson1CaptionTallestBarSouth, T.lesson.lesson1CaptionTrack, "src", "/media/captions/lesson-1.en.r4.vtt"),
  effect(S.lesson2CaptionMedianDefinitionMean, T.lesson.lesson2CaptionTrack, "src", "/media/captions/lesson-2.en.r1.vtt"),
  effect(S.lesson2CaptionOutlierConditionDropped, T.lesson.lesson2CaptionTrack, "src", "/media/captions/lesson-2.en.r2.vtt"),
  effect(S.playerCaptionsKeptAfterLessonChange, T.lesson.player, "captionsFollowLesson", false),
  effect(S.quiz1ScoreHeadersAddDueDate, T.grades.quiz1Score, "headerIds", ["grade-row-quiz1", "grade-col-score", "grade-col-due"]),
  effect(S.courseTotalRowBoundToQuiz1, T.grades.totalRow, "rowHeaderId", "grade-row-quiz1"),
  effect(S.scoreWeightHeaderIdsSwapped, T.grades.scoreHeader, "id", "grade-col-weight"),
  effect(S.scoreWeightHeaderIdsSwapped, T.grades.weightHeader, "id", "grade-col-score"),
  effect(S.wednesdayAfternoonSessionHeadersMorning, T.grades.sessionWednesdayAfternoon, "headerIds", ["sessions-row-wednesday", "sessions-col-morning"]),
  effect(S.syllabusModule2ControlsModule3Panel, T.lesson.syllabusModule2, "controlsPanel", 3),
  effect(S.sortNewestOrdersByRating, T.catalog.sortNewest, "sortKey", "rating"),
  effect(S.languageOptionSpanishNamedPortuguese, T.enroll.languageOptionSpanish, "accessibleName", "Portuguese"),
  effect(S.outlineLesson2NamedLesson4, T.lesson.outlineLesson2, "accessibleName", "Lesson 4: Correlation"),
  effect(S.carouselTab2NamedStatistics, T.catalog.carouselTab2, "accessibleName", "Slide 2 of 3: Statistics for Research"),
  effect(S.studyHoursChartAltTrendReversed, T.lesson.studyHoursChart, "alt", "Weekly study hours fall from 8 to 2 over six weeks."),
  effect(S.instructorPortraitAltDanielWeber, T.course.portrait, "alt", "Portrait of Daniel Weber"),
  effect(S.statisticsBannerAltDataAnalysis, T.statistics.banner, "alt", "Data Analysis Basics course banner"),
  effect(S.processDiagramAltReversed, T.lesson.processDiagram, "alt", "Process: Analyze, then Clean, then Collect."),
  effect(S.helpScreenshotAltGradebook, T.help.screenshot, "alt", "Screenshot of the gradebook"),
  effect(S.statisticsPageTitleDataAnalysis, T.page.statistics, "title", "Data Analysis Basics | Halden Academy"),
  effect(S.lesson2PageKeepsPreviousTitle, T.page.lesson2, "declaresTitle", false),
  effect(S.springTermTitleAutumn, T.grades.termSpring, "title", "Grades - Autumn term | Halden Academy"),
  effect(S.helpPageTitleNotFound, T.page.help, "title", "Page not found | Halden Academy"),
  effect(S.courseSearchLandmarkNewsletter, T.catalog.search, "accessibleName", "Newsletter sign-up"),
  effect(S.enrollFormLandmarkPayment, T.enroll.form, "accessibleName", "Payment details"),
  effect(S.videoRegionNamedCourseReviews, T.lesson.videoRegion, "accessibleName", "Course reviews"),
  effect(S.exampleSentenceLangPortuguese, T.spanish.exampleSentence, "lang", "pt"),
  effect(S.vocabLibraryLanguagesSwapped, T.spanish.vocabLibraryTerm, "lang", "en"),
  effect(S.vocabLibraryLanguagesSwapped, T.spanish.vocabLibraryGloss, "lang", "es"),
  effect(S.lessonTranscriptLangSpanish, T.lesson.transcript, "lang", "es"),
  effect(S.skipLinkTargetsFooter, T.shell.skipLink, "href", "#site-footer"),
  effect(S.emailSupportLinkPhoneScheme, T.help.emailSupport, "href", "tel:+497115550100"),
  effect(S.tocAssessmentTargetsSchedule, T.course.tocAssessment, "href", "#schedule"),
  effect(S.muteButtonNamedFullscreen, T.lesson.muteButton, "accessibleName", "Fullscreen"),
  effect(S.carouselArrowNamesSwapped, T.catalog.carouselPrevious, "accessibleName", "Next slide"),
  effect(S.carouselArrowNamesSwapped, T.catalog.carouselNext, "accessibleName", "Previous slide"),
  effect(S.leaveDialogCancelLeavesCourse, T.course.leaveDialogCancel, "activationAction", "leave"),
  effect(S.leaveDialogHeadingCourseCompleted, T.course.leaveDialogHeading, "text", "Course completed"),
  effect(S.statisticsCardHeadingVisualDesign, T.catalog.cardHeadingStatistics, "text", "Visual Design Foundations"),
  effect(S.progressHeadingIgnoresCompletion, T.lesson.progressHeading, "tracksCompletion", false),
  effect(S.deadlineFaqHeadingPasswordReset, T.help.faqDeadlineHeading, "text", "How do I reset my password?"),
  effect(S.helpPageKeepsPreviousLanguage, T.page.help, "declaresLanguage", false),
  effect(S.spanishCoursePageLangSpanish, T.page.spanish, "lang", "es"),
  effect(S.codeOfConductLabelNewsletter, T.enroll.codeOfConduct, "labelText", "Subscribe to the newsletter"),
  effect(S.studentIdLabelledByEmailHint, T.enroll.studentId, "labelledBy", "email-hint"),
  effect(S.exerciseUploadLabelProfilePhoto, T.lesson.exerciseUpload, "labelText", "Upload profile photo"),
  effect(S.emailDuplicateMessagePasswordLength, T.enroll.email, "duplicateMessage", "Password must be at least 8 characters."),
  effect(S.studentIdMessageSixLetters, T.enroll.studentIdValidation, "formatMessage", "Student ID must be 6 letters."),
  effect(S.emailFormatMessageLooksGood, T.enroll.email, "formatMessage", "Looks good!"),
  effect(S.selectAllMixedDeclaredChecked, T.course.selectAllDownloads, "ariaChecked", "true"),
  effect(S.birthDayAutocompleteMonth, T.enroll.birthDay, "autocomplete", "bday-month"),
  effect(S.outlineSelectionOnLesson3, T.lesson.outline, "selectedLesson", 3),
  effect(S.sortButtonExpandedStaysFalse, T.catalog.sortButton, "ariaExpanded", false),
  effect(S.languageSelectionStaysEnglish, T.enroll.languageListbox, "selectionFollowsChoice", false),
  effect(S.finalExamRowBoundToMidterm, T.grades.finalExamRow, "rowHeaderId", "grade-row-midterm"),
  effect(S.sessionsHeadingAssignmentDeadlines, T.grades.sessionsHeading, "text", "Assignment deadlines"),
  effect(S.introSayingDeclaredSpanish, T.spanish.introEnglishSaying, "lang", "es"),
  effect(S.statisticsCardLinkOpensVisualDesign, T.catalog.cardLinkStatistics, "activationTargetRoute", "/course/visual-design"),
  effect(S.previousLessonOpensFollowing, T.lesson.previousLesson, "opens", "following"),
  effect(S.jumpToFeesOpensHelp, T.course.jumpToFees, "activationTargetRoute", "/help"),
  effect(S.designFilterShowsDataCourses, T.catalog.categoryDesign, "activationTargetRoute", "/catalog?category=data"),
  effect(S.homeLinkOpensHelp, T.shell.homeLink, "activationTargetRoute", "/help"),
  effect(S.saveAndContinueStaysOnStep1, T.enroll.saveAndContinue, "advances", false),
  effect(S.expandAllCollapses, T.lesson.syllabusExpandAll, "action", "collapse"),
  effect(S.wednesdayCalendarConfirmsFriday, T.grades.calendarWednesday, "addsSessionOf", "friday"),
  effect(S.startQuizOpensLesson2, T.course.startQuiz, "activationTargetRoute", "/course/data-analysis/lesson-2"),
  effect(S.outlineLesson4OpensLesson2, T.lesson.outlineLesson4, "activationTargetRoute", "/course/data-analysis/lesson-2"),
  effect(S.germanOptionAppliesSpanish, T.enroll.languageOptionGerman, "appliesValue", "es"),
  effect(S.shareCopyLinkEmails, T.course.shareCopyLink, "resultMessage", "Link emailed to you."),
  effect(S.birthYearAutocompleteCardExpirationYear, T.enroll.birthYear, "autocomplete", "cc-exp-year"),
  effect(S.enrollmentConfirmationWrongCourse, T.enroll.confirmationHeading, "text", "Enrollment request for Data Analysis Basics received"),
  effect(S.quizPositionWrong, T.course.quizPosition, "text", "Question 3 of 3"),
]);

export function resolveCourseEffects(
  seedIds,
  effects = COURSE_EFFECTS,
  subjects = COURSE_SUBJECT_LIST,
  knownSeedIds = COURSE_BENCHMARK_SEED_IDS,
) {
  const activeSeedIds = resolveCourseSeedIds(seedIds, knownSeedIds);
  const knownSeeds = new Set(knownSeedIds);
  const knownSubjects = new Set(subjects.map((item) => item.id));

  effects.forEach((item, index) => validateEffect(item, index, knownSeeds, knownSubjects));

  const activeSeeds = new Set(activeSeedIds);
  const resolvedEffects = {};
  const claimedProperties = new Set();

  for (const item of effects) {
    if (!activeSeeds.has(item.seedId)) {
      continue;
    }

    const claimKey = `${item.subjectId}\u0000${item.property}`;
    if (claimedProperties.has(claimKey)) {
      throw new Error(`Duplicate course portal effect for ${item.subjectId}.${item.property}`);
    }

    claimedProperties.add(claimKey);
    resolvedEffects[item.subjectId] ??= {};
    resolvedEffects[item.subjectId][item.property] = item.value;
  }

  for (const subjectEffects of Object.values(resolvedEffects)) {
    Object.freeze(subjectEffects);
  }

  return Object.freeze(resolvedEffects);
}

export function getCourseEffect(resolvedEffects, subject, property, cleanValue = undefined) {
  const subjectEffects = resolvedEffects?.[subject.id];
  if (!subjectEffects || !Object.prototype.hasOwnProperty.call(subjectEffects, property)) {
    return cleanValue;
  }
  return subjectEffects[property];
}

export const CourseEffectsContext = createContext(Object.freeze({}));

export function useCourseEffect(subject, property, cleanValue = undefined) {
  return getCourseEffect(useContext(CourseEffectsContext), subject, property, cleanValue);
}

function validateEffect(item, index, knownSeeds, knownSubjects) {
  if (!item || typeof item !== "object") {
    throw new Error(`Course portal effect at index ${index} must be an object.`);
  }
  for (const field of ["seedId", "subjectId", "property"]) {
    if (typeof item[field] !== "string" || item[field].length === 0) {
      throw new Error(`Course portal effect at index ${index} has invalid ${field}.`);
    }
  }
  if (item.value === undefined) {
    throw new Error(`Course portal effect at index ${index} has undefined value.`);
  }
  if (!knownSeeds.has(item.seedId)) {
    throw new Error(`Unknown course portal benchmark seed: ${item.seedId}`);
  }
  if (!knownSubjects.has(item.subjectId)) {
    throw new Error(`Unknown course portal subject: ${item.subjectId}`);
  }
}
