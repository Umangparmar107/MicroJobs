// main.js

// Handle job details modal on browse_jobs.html
document.addEventListener("DOMContentLoaded", () => {
    const detailButtons = document.querySelectorAll("[data-job-title]");

    const modalTitle = document.getElementById("jobDetailTitle");
    const modalBody = document.getElementById("jobDetailBody");
    const modalBudget = document.getElementById("jobDetailBudget");
    const modalCategory = document.getElementById("jobDetailCategory");

    detailButtons.forEach(btn => {
        btn.addEventListener("click", () => {
            if (!modalTitle) return;

            const title = btn.getAttribute("data-job-title");
            const desc = btn.getAttribute("data-job-desc");
            const budget = btn.getAttribute("data-job-budget");
            const category = btn.getAttribute("data-job-category");

            modalTitle.textContent = title;
            modalBody.textContent = desc;
            modalBudget.textContent = "₹ " + budget;
            modalCategory.textContent = category;
        });
    });
});
