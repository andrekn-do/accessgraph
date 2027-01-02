function subject(id, testId, description, validationTargetTestId = testId) {
  return Object.freeze({ id, testId, description, validationTargetTestId });
}

export const COURSE_SUBJECTS = Object.freeze({
  page: Object.freeze({
    catalog: subject("course.page.catalog", "route-catalog", "Course catalogue route page, document title and language."),
    myCourses: subject("course.page.myCourses", "route-my-courses", "My courses route page, document title and language."),
    dataAnalysis: subject("course.page.dataAnalysis", "route-course-data-analysis", "Data Analysis Basics course page, document title and language."),
    lesson1: subject("course.page.lesson1", "route-lesson-1", "Lesson 1 page, document title and language."),
    lesson2: subject("course.page.lesson2", "route-lesson-2", "Lesson 2 page, document title and language.", "course-document"),
    lesson3: subject("course.page.lesson3", "route-lesson-3", "Lesson 3 page, document title and language."),
    lesson4: subject("course.page.lesson4", "route-lesson-4", "Lesson 4 page, document title and language."),
    quiz1: subject("course.page.quiz1", "route-quiz-1", "Module 1 quiz page, document title and language."),
    visualDesign: subject("course.page.visualDesign", "route-course-visual-design", "Visual Design Foundations course page, document title and language."),
    statistics: subject("course.page.statistics", "route-course-statistics", "Statistics for Research course page, document title and language.", "course-document"),
    spanish: subject(
      "course.page.spanish",
      "route-course-spanish",
      "Conversational Spanish course page, document title and language.",
      "course-document",
    ),
    spanishIntro: subject("course.page.spanishIntro", "route-course-spanish-intro", "Spanish course introduction page, document title and language."),
    grades: subject("course.page.grades", "route-grades", "Grades page, document title and language."),
    enroll: subject("course.page.enroll", "route-enroll", "Enrollment page, document title and language."),
    help: subject("course.page.help", "route-help", "Help page, document title and language.", "course-document"),
  }),
  shell: Object.freeze({
    homeLink: subject("course.shell.homeLink", "home-link", "Site logo link to the catalogue home."),
    skipLink: subject("course.shell.skipLink", "skip-link", "Skip link to the main content."),
    footer: subject("course.shell.footer", "site-footer", "Site footer."),
  }),
  catalog: Object.freeze({
    search: subject("course.catalog.search", "course-search", "Course search landmark."),
    sortButton: subject("course.catalog.sortButton", "sort-menu-button", "Sort menu button."),
    sortNewest: subject("course.catalog.sortNewest", "sort-option-newest", "Sort menu item for newest courses first."),
    sortRating: subject("course.catalog.sortRating", "sort-option-rating", "Sort menu item for highest rated courses first."),
    sortTitle: subject("course.catalog.sortTitle", "sort-option-title", "Sort menu item for alphabetical order."),
    carouselPrevious: subject("course.catalog.carouselPrevious", "carousel-previous", "Featured courses previous-slide button."),
    carouselNext: subject("course.catalog.carouselNext", "carousel-next", "Featured courses next-slide button."),
    carouselTab1: subject("course.catalog.carouselTab1", "carousel-tab-1", "Featured courses pager tab for slide 1."),
    carouselTab2: subject("course.catalog.carouselTab2", "carousel-tab-2", "Featured courses pager tab for slide 2."),
    carouselTab3: subject("course.catalog.carouselTab3", "carousel-tab-3", "Featured courses pager tab for slide 3."),
    categoryDesign: subject("course.catalog.category.design", "category-link-design", "Design courses category filter link."),
    cardLinkStatistics: subject("course.catalog.card.statistics.link", "course-link-statistics", "View link on the Statistics for Research card."),
    cardHeadingDataAnalysis: subject("course.catalog.card.dataAnalysis.heading", "course-card-heading-data-analysis", "Data Analysis Basics card heading."),
    cardHeadingVisualDesign: subject("course.catalog.card.visualDesign.heading", "course-card-heading-visual-design", "Visual Design Foundations card heading."),
    cardHeadingStatistics: subject("course.catalog.card.statistics.heading", "course-card-heading-statistics", "Statistics for Research card heading."),
    cardHeadingSpanish: subject("course.catalog.card.spanish.heading", "course-card-heading-spanish", "Conversational Spanish card heading."),
  }),
  course: Object.freeze({
    quizPosition: subject("course.dataAnalysis.quizPosition", "quiz-position", "Current question heading in the Module 1 quiz."),
    portrait: subject("course.dataAnalysis.portrait", "instructor-portrait", "Lead instructor portrait image."),
    tocAssessment: subject("course.dataAnalysis.toc.assessment", "toc-assessment", "On-page contents link to assessment criteria."),
    tocSchedule: subject("course.dataAnalysis.toc.schedule", "toc-schedule", "On-page contents link to the course schedule."),
    selectAllDownloads: subject("course.dataAnalysis.downloads.selectAll", "download-select-all", "Select-all checkbox for offline lesson downloads."),
    jumpToFees: subject("course.dataAnalysis.jumpToFees", "jump-to-fees", "On-page link to the Fees section."),
    startQuiz: subject("course.dataAnalysis.startQuiz", "start-quiz", "Button that opens the Module 1 quiz."),
    shareCopyLink: subject("course.dataAnalysis.share.copyLink", "share-copy-link", "Share menu item that copies the course link."),
    leaveButton: subject("course.dataAnalysis.leaveButton", "leave-course", "Button that opens the leave-course dialog."),
    leaveDialog: subject("course.dataAnalysis.leaveDialog", "leave-dialog", "Leave-course confirmation dialog."),
    leaveDialogHeading: subject("course.dataAnalysis.leaveDialog.heading", "leave-dialog-heading", "Leave-course dialog heading."),
    leaveDialogConfirm: subject("course.dataAnalysis.leaveDialog.confirm", "leave-dialog-confirm", "Leave-course dialog confirm button."),
    leaveDialogCancel: subject("course.dataAnalysis.leaveDialog.cancel", "leave-dialog-cancel", "Leave-course dialog cancel button."),
  }),
  lesson: Object.freeze({
    videoRegion: subject("course.lesson.videoRegion", "lesson-video-region", "Region around the lesson video player."),
    video: subject("course.lesson.video", "lesson-video", "Lesson video element."),
    player: subject("course.lesson.player", "lesson-player", "Lesson player that keeps its media across lesson changes.", "lesson-caption-track"),
    lesson1CaptionTrack: subject("course.lesson1.captionTrack", "lesson-caption-track", "Lesson 1 English captions track."),
    lesson2CaptionTrack: subject(
      "course.lesson2.captionTrack",
      null,
      "Lesson 2 English captions track.",
      "lesson-caption-track",
    ),
    muteButton: subject("course.lesson.muteButton", "video-mute", "Icon-only mute button."),
    fullscreenButton: subject("course.lesson.fullscreenButton", "video-fullscreen", "Icon-only fullscreen button."),
    transcriptToggle: subject("course.lesson.transcriptToggle", "transcript-toggle", "Show transcript disclosure button."),
    transcript: subject("course.lesson.transcript", "lesson-transcript", "Revealed lesson transcript."),
    studyHoursChart: subject("course.lesson.studyHoursChart", "study-hours-chart", "Weekly study hours line chart image."),
    processDiagram: subject("course.lesson.processDiagram", "process-diagram", "Analysis process diagram image."),
    syllabusExpandAll: subject("course.lesson.syllabus.expandAll", "syllabus-expand-all", "Button that expands every syllabus module."),
    syllabusModule1: subject("course.lesson.syllabus.module1", "syllabus-header-1", "Syllabus accordion header for Module 1."),
    syllabusModule2: subject("course.lesson.syllabus.module2", "syllabus-header-2", "Syllabus accordion header for Module 2."),
    syllabusModule3: subject("course.lesson.syllabus.module3", "syllabus-header-3", "Syllabus accordion header for Module 3."),
    outline: subject("course.lesson.outline", "course-outline-tree", "Course outline tree and its selected item."),
    outlineLesson1: subject("course.lesson.outline.lesson1", "outline-item-1", "Course outline tree item for Lesson 1."),
    outlineLesson2: subject("course.lesson.outline.lesson2", "outline-item-2", "Course outline tree item for Lesson 2."),
    outlineLesson3: subject("course.lesson.outline.lesson3", "outline-item-3", "Course outline tree item for Lesson 3."),
    outlineLesson4: subject("course.lesson.outline.lesson4", "outline-item-4", "Course outline tree item for Lesson 4."),
    lessonNavigation: subject("course.lesson.navigation", "lesson-navigation", "Previous/next lesson navigation."),
    previousLesson: subject("course.lesson.previousLink", "previous-lesson", "Previous lesson link and the lesson it opens."),
    nextLesson: subject("course.lesson.nextLink", "next-lesson", "Next lesson link."),
    progressHeading: subject("course.lesson.progressHeading", "progress-heading", "Heading that counts remaining lessons."),
    markComplete: subject("course.lesson.markComplete", "mark-complete", "Mark lesson complete button."),
    exerciseUpload: subject("course.lesson.exerciseUpload", "exercise-upload", "Chart exercise file input.", "exercise-upload-label"),
  }),
  statistics: Object.freeze({
    banner: subject("course.statistics.banner", "statistics-banner", "Statistics for Research course banner image."),
  }),
  spanish: Object.freeze({
    exampleSentence: subject("course.spanish.exampleSentence", "example-sentence", "Spanish example sentence."),
    vocabLibraryTerm: subject("course.spanish.vocab.library.term", "vocab-term-library", "Spanish vocabulary term la biblioteca."),
    vocabLibraryGloss: subject("course.spanish.vocab.library.gloss", "vocab-gloss-library", "English gloss of la biblioteca."),
    introEnglishSaying: subject("course.spanish.intro.englishSaying", "english-saying", "English saying quoted on the Spanish introduction page."),
  }),
  grades: Object.freeze({
    termAutumn: subject("course.grades.term.autumn", "term-tab-autumn", "Autumn term tab and its page title."),
    termSpring: subject("course.grades.term.spring", "term-tab-spring", "Spring term tab and its page title.", "course-document"),
    scoreHeader: subject("course.grades.header.score", "grade-header-score", "Gradebook Score column header."),
    weightHeader: subject("course.grades.header.weight", "grade-header-weight", "Gradebook Weight column header."),
    quiz1Score: subject("course.grades.quiz1.score", "grade-cell-quiz1-score", "Quiz 1 score cell."),
    projectWeight: subject("course.grades.project.weight", "grade-cell-project-weight", "Project weight cell."),
    finalExamRow: subject("course.grades.finalExamRow", "gradebook-row-final", "Final exam row data cells."),
    calendarWednesday: subject("course.grades.calendar.wednesday", "calendar-add-wednesday", "Add Wednesday session to calendar button."),
    sessionsHeading: subject("course.grades.sessionsHeading", "sessions-heading", "Live sessions section heading."),
    totalRow: subject("course.grades.totalRow", "grade-row-total", "Course total footer row cells."),
    sessionWednesdayAfternoon: subject("course.grades.sessions.wednesday.afternoon", "session-cell-wednesday-afternoon", "Wednesday afternoon live session cell."),
  }),
  enroll: Object.freeze({
    form: subject("course.enroll.form", "enroll-form", "Enrollment form landmark."),
    fullName: subject("course.enroll.fullName", "enroll-full-name", "Full name field."),
    email: subject("course.enroll.email", "enroll-email", "Email field.", "enroll-email-error"),
    studentId: subject("course.enroll.studentId", "enroll-student-id", "Student ID field."),
    studentIdValidation: subject("course.enroll.studentId.validationMessage", "enroll-student-id", "Student ID validation message.", "enroll-student-id-error"),
    birthDay: subject("course.enroll.birthDay", "enroll-birth-day", "Date of birth day field."),
    birthMonth: subject("course.enroll.birthMonth", "enroll-birth-month", "Date of birth month field."),
    birthYear: subject("course.enroll.birthYear", "enroll-birth-year", "Date of birth year field."),
    languageListbox: subject("course.enroll.languageListbox", "course-language-listbox", "Preferred course language listbox and its selection state."),
    languageOptionEnglish: subject("course.enroll.language.english", "language-option-en", "English course-language option."),
    languageOptionSpanish: subject("course.enroll.language.spanish", "language-option-es", "Spanish course-language option."),
    languageOptionGerman: subject("course.enroll.language.german", "language-option-de", "German course-language option."),
    saveAndContinue: subject("course.enroll.saveAndContinue", "enroll-submit", "Save and continue button of enrollment step 1."),
    confirmationHeading: subject("course.enroll.confirmationHeading", "enroll-confirmation-heading", "Heading of a submitted enrollment request."),
    codeOfConduct: subject("course.enroll.codeOfConduct", "enroll-code-of-conduct", "Required code-of-conduct checkbox.", "enroll-code-of-conduct-label"),
  }),
  help: Object.freeze({
    faqDeadlineHeading: subject("course.help.faq.deadline.heading", "faq-deadline-heading", "FAQ heading about the enrollment deadline."),
    screenshot: subject("course.help.screenshot", "enroll-screenshot", "Screenshot of the enrollment form."),
    emailSupport: subject("course.help.emailSupport", "email-support", "Email support link."),
    phoneSupport: subject("course.help.phoneSupport", "phone-support", "Phone support link."),
  }),
});

export const COURSE_SUBJECT_LIST = Object.freeze(collectSubjects(COURSE_SUBJECTS));

const subjectIds = COURSE_SUBJECT_LIST.map((item) => item.id);
if (new Set(subjectIds).size !== subjectIds.length) {
  throw new Error("Course portal subject IDs must be unique.");
}

export const COURSE_SUBJECT_BY_ID = Object.freeze(
  Object.fromEntries(COURSE_SUBJECT_LIST.map((item) => [item.id, item])),
);

export function getCourseSubject(subjectId) {
  return COURSE_SUBJECT_BY_ID[subjectId] ?? null;
}

function collectSubjects(group) {
  return Object.values(group).flatMap((value) =>
    typeof value?.id === "string" ? [value] : collectSubjects(value),
  );
}
