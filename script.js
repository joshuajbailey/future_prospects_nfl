// Get references to the DOM elements we'll be interacting with
const reloadBtn = document.getElementById('reloadDataBtn');
const prospectsContainer = document.getElementById('prospects-container');
const timestampEl = document.getElementById('last-refreshed');

/**
 * Creates the HTML string for the stats list.
 * @param {object} stats - An object containing player stats.
 * @returns {string} HTML string for a <ul> element.
 */
function createStatsList(stats) {
    let statsHtml = '<ul>';
    for (const [key, value] of Object.entries(stats)) {
        statsHtml += `<li><strong>${key}:</strong> ${value}</li>`;
    }
    statsHtml += '</ul>';
    return statsHtml;
}

/**
 * Creates the HTML element for a single player card.
 * @param {object} player - The player data object from the API.
 * @returns {HTMLElement} A div element representing the player card.
 */
function createPlayerCard(player) {
    const card = document.createElement('div');
    card.className = 'player-card';

    const statsList = createStatsList(player.stats);

    card.innerHTML = `
        <div class="player-info">
            <div class="player-name">#${player.rank} ${player.name}</div>
            <div><strong>Position:</strong> ${player.position}</div>
            <div><strong>School:</strong> ${player.school}</div>
            <div class="section-title">Player Summary:</div>
            <p>${player.summary}</p>
            <div class="section-title">2025 Stats (as of CURRENT WEEK):</div>
            ${statsList}
            <div><strong>Draft Projection:</strong> ${player.draftProjection}</div>
        </div>
        <div class="player-photo">
            <img src="${player.photoUrl}" alt="Photo of ${player.name}" onerror="this.onerror=null;this.src='https://via.placeholder.com/250';">
        </div>
    `;
    return card;
}

/**
 * Main function to fetch data from the backend and update the UI.
 */
async function refreshData() {
    // 1. Show a loading state to the user
    timestampEl.textContent = 'Fetching latest data...';
    prospectsContainer.innerHTML = ''; // Clear old cards

    try {
        // 2. Fetch data from our Python backend API
        // Note: The URL is simple because we run both on localhost.
        const response = await fetch('http://127.0.0.1:5000/api/prospects');
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();

        // 3. Update the timestamp with the time from the server
        timestampEl.textContent = `Last Refreshed: ${data.lastRefreshed}`;

        // 4. Create and append a card for each prospect
        data.prospects.forEach(player => {
            const playerCard = createPlayerCard(player);
            prospectsContainer.appendChild(playerCard);
        });

    } catch (error) {
        console.error("Failed to load prospect data:", error);
        timestampEl.textContent = "Error loading data. Is the backend server running?";
        prospectsContainer.innerHTML = `<p style="text-align:center; color:red;">Could not connect to the backend. Please ensure the 'app.py' server is running and try again.</p>`;
    }
}

// 5. Add Event Listeners
reloadBtn.addEventListener('click', refreshData);
document.addEventListener('DOMContentLoaded', refreshData); // Load data when the page first opens

