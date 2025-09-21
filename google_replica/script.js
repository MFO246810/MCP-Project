document.addEventListener('DOMContentLoaded', function() {
    const searchForm = document.getElementById('search-form');
    const searchInput = document.getElementById('search-input');
    const luckyBtn = document.getElementById('lucky-btn');

    searchForm.addEventListener('submit', function(event) {
        // Don't prevent default submission, let the form handle it.
        // The action attribute on the form is set to Google's search URL.
        // The input has the correct 'name="q"' attribute.
    });

    luckyBtn.addEventListener('click', function(event) {
        event.preventDefault(); // Prevent form submission
        // The standard 'I'm Feeling Lucky' behavior is complex.
        // For this replica, we'll redirect to Google Doodles as a fun alternative.
        window.location.href = 'https://www.google.com/doodles';
    });
});