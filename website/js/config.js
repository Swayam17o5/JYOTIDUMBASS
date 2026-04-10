// website/js/config.js

/**
 * TalentScope Configuration File
 * Handles environment-specific URLs for the Dashboard and API.
 */

const ENV = 'development'; // Change to 'production' before deployment

const CONFIG = {
    development: {
        // Streamlit local development URL
        dashboardUrl: 'http://localhost:8501',
        
        // Flask API local development URL
        apiUrl: 'http://localhost:5000'
    },
    production: {
        // Replace with your Streamlit Community Cloud app URL
        dashboardUrl: 'https://talentscope-dashboard.streamlit.app',
        
        // Replace with your Render.com deployed Flask API URL
        apiUrl: 'https://talentscope-api.onrender.com'
    }
};

const ENV_CONFIG = CONFIG[ENV];

export default ENV_CONFIG;
