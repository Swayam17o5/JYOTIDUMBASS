// website/js/main.js

import CONFIG from './config.js';

/**
 * Main Javascript for TalentScope landing page.
 * Fetches live data from the Flask API.
 */
document.addEventListener('DOMContentLoaded', () => {
    fetchSummaryStats();
});

async function fetchSummaryStats() {
    try {
        const response = await fetch(`${CONFIG.apiUrl}/api/summary`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Update DOM elements if they exist
        updateElement('stat-total-records', data.total_records);
        updateElement('stat-unique-roles', data.unique_roles);
        
        // Format salary
        if (data.avg_salary_usd) {
            const formattedSalary = new Intl.NumberFormat('en-US', {
                style: 'currency',
                currency: 'USD',
                maximumFractionDigits: 0
            }).format(data.avg_salary_usd);
            updateElement('stat-avg-salary', formattedSalary);
        }
        
        updateElement('stat-countries', data.countries_covered);
        
    } catch (error) {
        console.error("Could not fetch summary stats from API API:", error);
        // Fallback display if API fails
        updateElement('stat-total-records', "3,755 (Offline)");
        updateElement('stat-avg-salary', "$137,570 (Offline)");
    }
}

function updateElement(id, value) {
    const el = document.getElementById(id);
    if (el) {
        el.textContent = value;
    }
}
