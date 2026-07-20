// app.js - Student Portal interactivity (ES6+, DOM manipulation)
import { courses } from "./data.js";

/* -----------------------------------------------------------
   Task 1: ES6+ syntax practice
   ----------------------------------------------------------- */

// Destructuring inside a loop
for (const { name, credits } of courses) {
  console.log(`${name} is worth ${credits} credits`);
}

// map(): formatted display strings
const formattedCourses = courses.map(
  (c) => `${c.code} — ${c.name} (${c.credits} credits)`,
);
console.log("Formatted courses:", formattedCourses);

// filter(): courses with 4+ credits
const heavyCourses = courses.filter((c) => c.credits >= 4);
console.log("Courses with 4+ credits:", heavyCourses.length);

// reduce(): total credits
const totalCreditsCount = courses.reduce((sum, c) => sum + c.credits, 0);
console.log("Total credits enrolled:", totalCreditsCount);

/* -----------------------------------------------------------
   Task 2: DOM selection & dynamic rendering
   ----------------------------------------------------------- */

const courseGrid = document.querySelector(".course-grid");
const totalCreditsEl = document.getElementById("total-credits");
const selectedCourseEl = document.getElementById("selected-course");

// Render an array of course objects into the grid
function renderCourses(list) {
  courseGrid.innerHTML = ""; // clear before re-render to avoid duplicates

  const fragment = document.createDocumentFragment(); // batch DOM update

  list.forEach((course) => {
    const article = document.createElement("article");
    article.className = "course-card";
    article.dataset.id = course.id; // used for event delegation lookup
    article.innerHTML = `
      <h3>${course.name}</h3>
      <p>${course.code}</p>
      <span class="credits">${course.credits} credits</span>
    `;
    fragment.appendChild(article);
  });

  courseGrid.appendChild(fragment);
  updateTotalCredits(list);
}

function updateTotalCredits(list) {
  const total = list.reduce((sum, c) => sum + c.credits, 0);
  totalCreditsEl.textContent = `Total credits: ${total}`;
}

renderCourses(courses);

/* -----------------------------------------------------------
   Task 3: Event listeners & interactivity
   ----------------------------------------------------------- */

// Live search filter
const searchInput = document.getElementById("search-courses");
searchInput.addEventListener("input", (e) => {
  const term = e.target.value.toLowerCase();
  const filtered = courses.filter((c) => c.name.toLowerCase().includes(term));
  renderCourses(filtered);
});

// Sort by credits (descending)
const sortBtn = document.getElementById("sort-credits-btn");
sortBtn.addEventListener("click", () => {
  const sorted = [...courses].sort((a, b) => b.credits - a.credits);
  renderCourses(sorted);
});

// Event delegation: single listener on the grid container
courseGrid.addEventListener("click", (e) => {
  const card = e.target.closest(".course-card");
  if (!card) return;

  const course = courses.find((c) => c.id === Number(card.dataset.id));
  if (course) {
    selectedCourseEl.textContent = `${course.name} — Grade: ${course.grade}`;
  }
});
