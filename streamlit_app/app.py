import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta
import time
import json
from paths import DATA_PATH, LOG_FILE
from config import API_BASE_URL, USE_DIRECT_MODEL
from ui_icons import icon, heading, sidebar_heading, alert_html

# Page configuration with custom theme
st.set_page_config(
    page_title="Smart Grid Demand Forecast",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

#start
# Enhanced Solar Dashboard CSS - Professional Edition with Creative Improvements

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0&display=swap');
    
    .ms-icon {
        font-family: 'Material Symbols Outlined';
        font-weight: normal;
        font-style: normal;
        font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        display: inline-block;
        vertical-align: middle;
        line-height: 1;
        letter-spacing: normal;
        text-transform: none;
        white-space: nowrap;
        word-wrap: normal;
        direction: ltr;
        -webkit-font-smoothing: antialiased;
    }
    
    /* Import modern fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');
    
    /* CSS Variables for consistent theming */
    :root {
        --solar-yellow: #FFB900;
        --solar-orange: #FF8C00;
        --solar-blue: #0078D4;
        --solar-green: #107C10;
        --solar-red: #D13438;
        --solar-cyan: #00BCF2;
        --solar-purple: #8764B8;
        --text-primary: #1A1A1A;
        --text-secondary: #424242;
        --text-tertiary: #6B6B6B;
        --text-accent: #0078D4;
        --text-white: #FFFFFF;
        --background-primary: #F8F9FA;
        --background-secondary: #FFFFFF;
        --background-glass: rgba(255, 255, 255, 0.95);
        --background-overlay: rgba(248, 249, 250, 0.98);
        --background-sidebar: #2C2C2C;
        --background-sidebar-hover: #3A3A3A;
        --border-color: rgba(0, 0, 0, 0.12);
        --border-light: rgba(0, 0, 0, 0.08);
        --border-dark: #1A1A1A;
        --border-graph: #000000;
        --shadow-light: 0 2px 8px rgba(0, 0, 0, 0.1);
        --shadow-medium: 0 4px 16px rgba(0, 0, 0, 0.15);
        --shadow-heavy: 0 8px 32px rgba(0, 0, 0, 0.2);
        --shadow-graph: 0 4px 12px rgba(0, 0, 0, 0.3);
        --solar-glow: 0 0 20px rgba(0, 120, 212, 0.3);
        --border-radius: 12px;
        --border-radius-large: 16px;
        --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        --bounce: cubic-bezier(0.68, -0.55, 0.265, 1.55);
    }
    
    /* Global reset with enhanced animations */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
        transition: var(--transition);
    }
    
    /* Enhanced main app with subtle solar background */
    .stApp {
        background: var(--background-primary);
        min-height: 100vh;
        position: relative;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        line-height: 1.6;
        color: var(--text-primary);
        overflow-x: hidden;
    }
    
    /* Creative animated background pattern */
    .stApp::before {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: 
        radial-gradient(circle at 15% 25%, rgba(255, 215, 0, 0.08) 0%, transparent 40%),
        radial-gradient(circle at 85% 15%, rgba(30, 144, 255, 0.06) 0%, transparent 40%),
        radial-gradient(circle at 75% 75%, rgba(50, 205, 50, 0.08) 0%, transparent 40%),
        radial-gradient(circle at 25% 85%, rgba(255, 140, 0, 0.06) 0%, transparent 40%);
    animation: solarParticles 20s ease-in-out infinite;
    pointer-events: none;
    z-index: 0;
}

    }
    
    @keyframes creativeFlow {
        0%, 100% { 
            opacity: 0.7; 
            transform: scale(1) rotate(0deg); 
        }
        33% { 
            opacity: 1; 
            transform: scale(1.02) rotate(0.5deg); 
        }
        66% { 
            opacity: 0.9; 
            transform: scale(1.01) rotate(-0.5deg); 
        }
    }
            @keyframes solarParticles {
    0%, 100% { transform: translateY(0px) rotate(0deg); opacity: 0.8; }
    33% { transform: translateY(-15px) rotate(120deg); opacity: 1; }
    66% { transform: translateY(-8px) rotate(240deg); opacity: 0.9; }
}
            .stApp::after {
    display: none !important;
}

@keyframes floatingSolarIcons {
    0% { transform: translateY(100vh) rotate(0deg); }
    100% { transform: translateY(-100vh) rotate(360deg); }
}


    
    .main {
        background: transparent;
        padding: 2rem 1rem;
        max-width: 1400px;
        margin: 0 auto;
        position: relative;
        z-index: 2;
    }
    
    /* ENHANCED SIDEBAR STYLING */
    .css-1d391kg {
        background: var(--background-sidebar) !important;
        border-right: 2px solid var(--border-dark) !important;
        box-shadow: var(--shadow-heavy) !important;
        backdrop-filter: blur(10px);
        position: relative;
        z-index: 100;
    }
    
    .css-1d391kg::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(180deg, 
            rgba(0, 120, 212, 0.05) 0%, 
            transparent 30%, 
            transparent 70%, 
            rgba(16, 124, 16, 0.05) 100%);
        pointer-events: none;
        z-index: 1;
    }
    
    /* Sidebar content styling */
    .css-1d391kg .css-1v0mbdj {
        background: rgba(58, 58, 58, 0.8) !important;
        color: var(--text-white) !important;
        border-radius: 8px !important;
        margin: 4px 8px !important;
        padding: 12px 16px !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        font-weight: 500 !important;
        font-family: 'Inter', sans-serif !important;
        position: relative;
        z-index: 2;
        transition: all 0.3s ease !important;
    }
    
    .css-1d391kg .css-1v0mbdj:hover {
        background: var(--background-sidebar-hover) !important;
        color: var(--solar-cyan) !important;
        transform: translateX(4px) !important;
        border-color: var(--solar-cyan) !important;
        box-shadow: 0 4px 12px rgba(0, 188, 242, 0.2) !important;
    }
    
    /* Sidebar header styling */
    .css-1d391kg .css-1v0mbdj h1,
    .css-1d391kg .css-1v0mbdj h2,
    .css-1d391kg .css-1v0mbdj h3 {
        color: var(--text-white) !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 600 !important;
        margin-bottom: 1rem !important;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3) !important;
    }
    
    /* Sidebar input styling */
    .css-1d391kg input,
    .css-1d391kg select {
        background: rgba(26, 26, 26, 0.8) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        color: var(--text-white) !important;
        border-radius: 6px !important;
        padding: 8px 12px !important;
    }
    
    .css-1d391kg input:focus,
    .css-1d391kg select:focus {
        border-color: var(--solar-cyan) !important;
        box-shadow: 0 0 0 2px rgba(0, 188, 242, 0.2) !important;
    }
    
    /* ENHANCED TITLE ALIGNMENT AND STYLING */
    .main-title {
        font-family: 'Poppins', sans-serif;
        font-size: clamp(2.8rem, 6vw, 4.5rem);
        font-weight: 800;
        text-align: center;
        color: var(--text-primary);
        margin: 0 auto 3rem auto;
        position: relative;
        letter-spacing: -0.03em;
        animation: titleSlideIn 1s ease-out;
        max-width: 1200px;
        padding: 0 1rem;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        background: linear-gradient(135deg, var(--text-primary), var(--text-secondary));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .main-title::before {
        display: none;
    }
    
    .title-logo-wrap {
        display: flex;
        justify-content: center;
        margin-bottom: 0.25rem;
        animation: titleIconFloat 3s ease-in-out infinite;
    }
    
    .title-logo-wrap .ms-icon {
        font-size: 48px !important;
        color: var(--solar-blue);
        filter: drop-shadow(0 2px 6px rgba(0, 120, 212, 0.3));
    }
    
    .main-title::after {
        content: '';
        position: absolute;
        bottom: -12px;
        left: 50%;
        transform: translateX(-50%);
        width: 120px;
        height: 6px;
        background: linear-gradient(90deg, 
            var(--solar-blue), 
            var(--solar-cyan), 
            var(--solar-green), 
            var(--solar-yellow));
        border-radius: 3px;
        animation: underlineGlow 2s ease-out 0.8s both;
        box-shadow: 0 0 10px rgba(0, 120, 212, 0.4);
    }
    
    @keyframes titleSlideIn {
        0% { opacity: 0; transform: translateY(-50px) scale(0.9); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }
    
    @keyframes titleIconFloat {
        0%, 100% { transform: translateX(-50%) translateY(0px); }
        50% { transform: translateX(-50%) translateY(-10px); }
    }
    
    @keyframes underlineGlow {
        0% { width: 0; opacity: 0; }
        100% { width: 120px; opacity: 1; }
    }
    
    /* Professional section headers with creative enhancements */
    .section-header {
        font-family: 'Poppins', sans-serif;
        font-size: 1.3rem;
        font-weight: 700;
        color: var(--text-primary);
        margin: 2.5rem 0 1.5rem 0;
        padding: 1rem 1.8rem;
        background: var(--background-secondary);
        border: 2px solid var(--border-light);
        border-radius: var(--border-radius-large);
        position: relative;
        box-shadow: var(--shadow-medium);
        display: flex;
        align-items: center;
        gap: 1rem;
        animation: sectionSlideIn 0.8s ease-out;
        overflow: hidden;
    }
    
    .section-header::before {
        content: '';
        width: 6px;
        height: 28px;
        background: linear-gradient(135deg, var(--solar-blue), var(--solar-cyan));
        border-radius: 3px;
        flex-shrink: 0;
        animation: sectionBarGlow 2s ease-in-out infinite;
    }
    
    .section-header::after {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent 0%, 
            rgba(0, 120, 212, 0.05) 50%, 
            transparent 100%);
        animation: sectionShimmer 3s ease-in-out infinite;
    }
    
    @keyframes sectionBarGlow {
        0%, 100% { box-shadow: 0 0 5px rgba(0, 120, 212, 0.3); }
        50% { box-shadow: 0 0 15px rgba(0, 120, 212, 0.6); }
    }
    
    @keyframes sectionShimmer {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    /* ENHANCED GRAPH CONTAINERS WITH BLACK BORDERS */
    .chart-container,
    .stPlotlyChart,
    .js-plotly-plot,
    .plotly-graph-div {
        background: var(--background-secondary) !important;
        border: 3px solid var(--border-graph) !important;
        border-radius: var(--border-radius) !important;
        padding: 1.5rem !important;
        margin: 2rem 0 !important;
        box-shadow: var(--shadow-graph) !important;
        position: relative !important;
        animation: chartSlideIn 1s ease-out !important;
        overflow: hidden !important;
    }
    
    .chart-container::before,
    .stPlotlyChart::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 3px;
        background: linear-gradient(90deg, 
            var(--solar-blue), 
            var(--solar-cyan), 
            var(--solar-green), 
            var(--solar-yellow));
        z-index: 1;
    }
    
    /* Enhanced gauge chart styling */
    .gauge-container {
        background: var(--background-secondary);
        border: 3px solid var(--border-graph);
        border-radius: var(--border-radius-large);
        padding: 2rem;
        margin: 2rem 0;
        box-shadow: var(--shadow-graph);
        position: relative;
        animation: gaugeSlideIn 1s ease-out;
    }
    
    .gauge-container::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        border-radius: var(--border-radius-large);
        background: linear-gradient(135deg, 
            rgba(0, 120, 212, 0.03) 0%, 
            rgba(16, 124, 16, 0.03) 100%);
        pointer-events: none;
        z-index: 1;
    }
    
    @keyframes gaugeSlideIn {
        0% { opacity: 0; transform: scale(0.9) rotate(-5deg); }
        100% { opacity: 1; transform: scale(1) rotate(0deg); }
    }
    
    /* Enhanced glass cards with creative styling */
    .glass-card {
        background: var(--background-glass);
        backdrop-filter: blur(15px);
        border: 2px solid var(--border-light);
        border-radius: var(--border-radius-large);
        padding: 2.5rem;
        margin: 1.5rem 0;
        position: relative;
        overflow: hidden;
        transition: var(--transition);
        box-shadow: var(--shadow-medium);
        animation: cardFadeIn 0.8s ease-out;
    }
    
    .glass-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 1px;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(0, 120, 212, 0.5), 
            transparent);
        animation: cardShimmer 2s ease-in-out infinite;
    }
    
    .glass-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-heavy);
        border-color: var(--border-color);
    }
    
    @keyframes cardShimmer {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    /* Enhanced status indicators with creative animations */
    .status-indicator-container {
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 1.5rem;
        position: relative;
        background: var(--background-secondary);
        border: 2px solid var(--border-light);
        border-radius: var(--border-radius);
        margin: 1rem 0;
        animation: statusSlideIn 0.6s ease-out;
    }
    
    .status-indicator {
        display: inline-block;
        width: 14px;
        height: 14px;
        border-radius: 50%;
        margin-right: 12px;
        position: relative;
        animation: statusPulse 2s ease-in-out infinite;
    }
    
    .status-indicator::before {
        content: '';
        position: absolute;
        top: -3px;
        left: -3px;
        width: 20px;
        height: 20px;
        border-radius: 50%;
        border: 2px solid currentColor;
        opacity: 0.3;
        animation: statusRipple 2s ease-in-out infinite;
    }
    
    .status-online { 
        background: var(--solar-green);
        color: var(--solar-green);
        box-shadow: 0 0 12px rgba(16, 124, 16, 0.5);
    }
    
    .status-warning { 
        background: var(--solar-orange);
        color: var(--solar-orange);
        box-shadow: 0 0 12px rgba(255, 140, 0, 0.5);
    }
    
    .status-error { 
        background: var(--solar-red);
        color: var(--solar-red);
        box-shadow: 0 0 12px rgba(209, 52, 56, 0.5);
    }
    
    @keyframes statusRipple {
        0% { transform: scale(0.8); opacity: 0.3; }
        50% { transform: scale(1.2); opacity: 0.1; }
        100% { transform: scale(1.5); opacity: 0; }
    }
    
    /* Enhanced metric displays with creative styling */
    .metric-display {
        background: var(--background-secondary);
        border: 2px solid var(--border-light);
        border-radius: var(--border-radius-large);
        padding: 2rem;
        text-align: center;
        position: relative;
        overflow: hidden;
        transition: var(--transition);
        margin: 1rem;
        box-shadow: var(--shadow-medium);
        animation: metricSlideIn 1s ease-out;
    }
    
    .metric-display::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg, 
            rgba(0, 120, 212, 0.02) 0%, 
            rgba(16, 124, 16, 0.02) 50%,
            rgba(255, 185, 0, 0.02) 100%);
        pointer-events: none;
        z-index: 1;
        animation: metricGlow 3s ease-in-out infinite;
    }
    
    .metric-display:hover {
        transform: translateY(-6px) scale(1.02);
        box-shadow: var(--shadow-heavy);
        border-color: var(--border-color);
    }
    
    @keyframes metricGlow {
        0%, 100% { opacity: 0.5; }
        50% { opacity: 1; }
    }
    
    .metric-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.5rem;
        font-weight: 800;
        color: var(--text-primary);
        margin-bottom: 0.8rem;
        letter-spacing: -0.02em;
        animation: valueCounter 1.2s ease-out;
        position: relative;
        z-index: 2;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .metric-label {
        font-family: 'Inter', sans-serif;
        font-size: 0.9rem;
        color: var(--text-secondary);
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        position: relative;
        z-index: 2;
    }
    
    @keyframes valueCounter {
        0% { opacity: 0; transform: translateY(15px) scale(0.8); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }
    
    /* Enhanced button styling with creative effects */
    .stButton > button {
        background: linear-gradient(135deg, var(--solar-blue), var(--solar-cyan));
        border: none;
        border-radius: var(--border-radius-large);
        color: var(--text-white);
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        font-size: 1.1rem;
        padding: 1.2rem 3rem;
        position: relative;
        overflow: hidden;
        transition: var(--transition);
        box-shadow: var(--shadow-medium);
        text-transform: none;
        letter-spacing: 0.5px;
        width: 100%;
        max-width: 320px;
        margin: 1.5rem auto;
        display: block;
        animation: buttonSlideIn 0.8s ease-out;
    }
    
    .stButton > button::before {
        content: '⚡';
        position: absolute;
        left: 1.5rem;
        top: 50%;
        transform: translateY(-50%);
        font-size: 1.3rem;
        opacity: 0.9;
        animation: buttonIconPulse 2s ease-in-out infinite;
    }
    
    .stButton > button::after {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent, 
            rgba(255, 255, 255, 0.2), 
            transparent);
        animation: buttonShimmer 2s ease-in-out infinite;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.02);
        box-shadow: var(--shadow-heavy);
        background: linear-gradient(135deg, var(--solar-cyan), var(--solar-blue));
    }
    
    .stButton > button:active {
        transform: translateY(-1px) scale(0.98);
        box-shadow: var(--shadow-medium);
    }
    
    @keyframes buttonIconPulse {
        0%, 100% { transform: translateY(-50%) scale(1); }
        50% { transform: translateY(-50%) scale(1.2); }
    }
    
    @keyframes buttonShimmer {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    /* Enhanced form inputs with creative styling */
    .stNumberInput > div > div > input,
    .stTextInput > div > div > input,
    .stSelectbox > div > div > select {
        background: var(--background-secondary);
        border: 2px solid var(--border-light);
        border-radius: var(--border-radius);
        color: var(--text-primary);
        font-family: 'Inter', sans-serif;
        font-size: 1rem;
        font-weight: 500;
        padding: 1rem 1.5rem;
        transition: var(--transition);
        box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.05);
        position: relative;
    }
    
    .stNumberInput > div > div > input:focus,
    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: var(--solar-blue);
        box-shadow: 0 0 0 4px rgba(0, 120, 212, 0.15);
        outline: none;
        background: var(--background-secondary);
        transform: translateY(-1px);
    }
    
    /* Enhanced input labels with better contrast */
    .stNumberInput > label,
    .stTextInput > label,
    .stSelectbox > label {
        font-family: 'Inter', sans-serif;
        font-size: 1rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.8rem;
        display: block;
        text-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
    }
    
    /* Professional alert system with enhanced styling */
    .alert {
        padding: 1.5rem 2rem;
        border-radius: var(--border-radius-large);
        margin: 1.5rem 0;
        position: relative;
        backdrop-filter: blur(10px);
        border: 2px solid var(--border-light);
        animation: alertSlideIn 0.6s ease-out;
        box-shadow: var(--shadow-medium);
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        overflow: hidden;
    }
    
    .alert::before {
        display: none;
    }
    
    .ui-fa-icon {
        vertical-align: middle;
        display: inline-block;
        line-height: 1;
    }
    
    .icon-heading {
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }
    
    .footer-brand .ui-icon-wrap svg {
        opacity: 0.9;
    }
    
    .alert-success {
        background: rgba(16, 124, 16, 0.1);
        color: var(--solar-green);
        border-color: rgba(16, 124, 16, 0.3);
    }
    
    .alert-warning {
        background: rgba(255, 140, 0, 0.1);
        color: var(--solar-orange);
        border-color: rgba(255, 140, 0, 0.3);
    }
    
    .alert-error {
        background: rgba(209, 52, 56, 0.1);
        color: var(--solar-red);
        border-color: rgba(209, 52, 56, 0.3);
    }
    
    @keyframes alertBarGlow {
        0%, 100% { opacity: 0.6; }
        50% { opacity: 1; }
    }
    
    /* Enhanced tabs with creative styling */
    .stTabs [data-baseweb="tab-list"] {
        background: var(--background-secondary);
        border-radius: var(--border-radius-large);
        padding: 6px;
        gap: 6px;
        box-shadow: var(--shadow-medium);
        border: 2px solid var(--border-light);
        position: relative;
        overflow: hidden;
    }
    
    .stTabs [data-baseweb="tab-list"]::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            rgba(0, 120, 212, 0.02) 0%, 
            rgba(16, 124, 16, 0.02) 50%, 
            rgba(255, 185, 0, 0.02) 100%);
        pointer-events: none;
        z-index: 1;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: var(--border-radius);
        color: var(--text-secondary);
        border: none;
        transition: var(--transition);
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        padding: 1rem 2rem;
        position: relative;
        z-index: 2;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: var(--background-primary);
        color: var(--text-primary);
        transform: translateY(-2px);
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: var(--solar-blue);
        color: var(--text-white);
        font-weight: 700;
        box-shadow: var(--shadow-medium);
        transform: translateY(-1px);
    }
    
    /* Enhanced progress bars with creative styling */
    .stProgress > div > div {
        background: var(--background-primary);
        border-radius: 8px;
        height: 12px;
        overflow: hidden;
        box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.15);
        border: 1px solid var(--border-light);
        position: relative;
    }
    
    .stProgress > div > div::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent 0%, 
            rgba(255, 255, 255, 0.3) 50%, 
            transparent 100%);
        animation: progressShimmer 2s ease-in-out infinite;
    }
    
   .stProgress > div > div > div {
        background: linear-gradient(90deg, var(--solar-blue), var(--solar-cyan));
        border-radius: 6px;
        height: 100%;
        position: relative;
        overflow: hidden;
        animation: progressFill 1.5s ease-out;
    }
    
    .stProgress > div > div > div::after {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent 0%, 
            rgba(255, 255, 255, 0.4) 50%, 
            transparent 100%);
        animation: progressGlow 2s ease-in-out infinite;
    }
    
    @keyframes progressShimmer {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    @keyframes progressFill {
        0% { width: 0%; }
        100% { width: 100%; }
    }
    
    @keyframes progressGlow {
        0%, 100% { opacity: 0.3; }
        50% { opacity: 0.8; }
    }
    
    /* Enhanced columns with creative spacing */
    .stColumns {
        gap: 2rem;
        margin: 2rem 0;
    }
    
    .stColumns > div {
        background: var(--background-secondary);
        border: 2px solid var(--border-light);
        border-radius: var(--border-radius-large);
        padding: 2rem;
        position: relative;
        overflow: hidden;
        box-shadow: var(--shadow-medium);
        transition: var(--transition);
        animation: columnSlideIn 0.8s ease-out;
    }
    
    .stColumns > div::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 2px;
        background: linear-gradient(90deg, 
            var(--solar-blue), 
            var(--solar-cyan), 
            var(--solar-green));
        z-index: 1;
    }
    
    .stColumns > div:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-heavy);
        border-color: var(--border-color);
    }
    
    @keyframes columnSlideIn {
        0% { opacity: 0; transform: translateY(30px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    /* Enhanced expander with creative styling */
    .stExpander {
        background: var(--background-secondary);
        border: 2px solid var(--border-light);
        border-radius: var(--border-radius-large);
        margin: 1.5rem 0;
        overflow: hidden;
        box-shadow: var(--shadow-medium);
        position: relative;
        animation: expanderSlideIn 0.6s ease-out;
    }
    
    .stExpander::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg, 
            rgba(0, 120, 212, 0.02) 0%, 
            rgba(16, 124, 16, 0.02) 100%);
        pointer-events: none;
        z-index: 1;
    }
    
    .stExpander > div > div {
        background: transparent;
        border: none;
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        color: var(--text-primary);
        padding: 1.5rem 2rem;
        position: relative;
        z-index: 2;
        transition: var(--transition);
    }
    
    .stExpander > div > div:hover {
        background: var(--background-primary);
        color: var(--solar-blue);
    }
    
    @keyframes expanderSlideIn {
        0% { opacity: 0; transform: scaleY(0.9); }
        100% { opacity: 1; transform: scaleY(1); }
    }
    
    /* Enhanced sidebar widgets with creative styling */
    .stSidebar .stSelectbox,
    .stSidebar .stNumberInput,
    .stSidebar .stTextInput {
        margin-bottom: 1.5rem;
        position: relative;
    }
    
    .stSidebar .stSelectbox::before,
    .stSidebar .stNumberInput::before,
    .stSidebar .stTextInput::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 3px;
        height: 100%;
        background: linear-gradient(180deg, 
            var(--solar-blue), 
            var(--solar-cyan));
        border-radius: 2px;
        animation: sidebarAccent 3s ease-in-out infinite;
    }
    
    @keyframes sidebarAccent {
        0%, 100% { opacity: 0.6; }
        50% { opacity: 1; }
    }
    
    /* Enhanced dataframe styling with creative borders */
    .stDataFrame {
        background: var(--background-secondary);
        border: 3px solid var(--border-graph);
        border-radius: var(--border-radius-large);
        padding: 1.5rem;
        margin: 2rem 0;
        box-shadow: var(--shadow-graph);
        overflow: hidden;
        position: relative;
        animation: dataFrameSlideIn 0.8s ease-out;
    }
    
    .stDataFrame::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 3px;
        background: linear-gradient(90deg, 
            var(--solar-blue), 
            var(--solar-cyan), 
            var(--solar-green), 
            var(--solar-yellow));
        z-index: 1;
    }
    
    .stDataFrame table {
        border-collapse: collapse;
        width: 100%;
        font-family: 'Inter', sans-serif;
        font-size: 0.9rem;
        position: relative;
        z-index: 2;
    }
    
    .stDataFrame th {
        background: var(--background-primary);
        color: var(--text-primary);
        font-weight: 700;
        padding: 1rem;
        border-bottom: 2px solid var(--border-color);
        text-align: left;
    }
    
    .stDataFrame td {
        padding: 0.8rem 1rem;
        border-bottom: 1px solid var(--border-light);
        color: var(--text-secondary);
        transition: var(--transition);
    }
    
    .stDataFrame tr:hover td {
        background: var(--background-primary);
        color: var(--text-primary);
    }
    
    @keyframes dataFrameSlideIn {
        0% { opacity: 0; transform: translateX(-20px); }
        100% { opacity: 1; transform: translateX(0); }
    }
    
    /* Enhanced error messages with creative styling */
    .stException {
        background: rgba(209, 52, 56, 0.1);
        border: 2px solid rgba(209, 52, 56, 0.3);
        border-radius: var(--border-radius-large);
        padding: 1.5rem;
        margin: 1.5rem 0;
        color: var(--solar-red);
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        position: relative;
        animation: errorSlideIn 0.6s ease-out;
        box-shadow: var(--shadow-medium);
    }
    
    .stException::before {
        content: '';
        display: none;
    }
    
    @keyframes errorIconBounce {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.2); }
    }
    
    /* Enhanced success messages with creative styling */
    .stSuccess {
        background: rgba(16, 124, 16, 0.1);
        border: 2px solid rgba(16, 124, 16, 0.3);
        border-radius: var(--border-radius-large);
        padding: 1.5rem;
        margin: 1.5rem 0;
        color: var(--solar-green);
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        position: relative;
        animation: successSlideIn 0.6s ease-out;
        box-shadow: var(--shadow-medium);
    }
    
    .stSuccess::before {
        content: '';
        display: none;
    }
    
    @keyframes successIconPulse {
        0%, 100% { opacity: 0.8; }
        50% { opacity: 1; }
    }
    
    /* Enhanced info messages with creative styling */
    .stInfo {
        background: rgba(0, 120, 212, 0.1);
        border: 2px solid rgba(0, 120, 212, 0.3);
        border-radius: var(--border-radius-large);
        padding: 1.5rem;
        margin: 1.5rem 0;
        color: var(--solar-blue);
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        position: relative;
        animation: infoSlideIn 0.6s ease-out;
        box-shadow: var(--shadow-medium);
    }
    
    .stInfo::before {
        content: '';
        display: none;
    }
    
    @keyframes infoIconGlow {
        0%, 100% { filter: brightness(1); }
        50% { filter: brightness(1.3); }
    }
    
    /* Enhanced warning messages with creative styling */
    .stWarning {
        background: rgba(255, 140, 0, 0.1);
        border: 2px solid rgba(255, 140, 0, 0.3);
        border-radius: var(--border-radius-large);
        padding: 1.5rem;
        margin: 1.5rem 0;
        color: var(--solar-orange);
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        position: relative;
        animation: warningSlideIn 0.6s ease-out;
        box-shadow: var(--shadow-medium);
    }
    
    .stWarning::before {
        content: '';
        display: none;
    }
    
    @keyframes warningIconFlash {
        0%, 100% { opacity: 0.8; }
        50% { opacity: 1; }
    }
    
    /* Enhanced spinner with creative styling */
    .stSpinner {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 2rem;
        position: relative;
    }
    
    .stSpinner::before {
        content: '';
        width: 40px;
        height: 40px;
        border: 4px solid var(--border-light);
        border-top: 4px solid var(--solar-blue);
        border-radius: 50%;
        animation: spinnerRotate 1s linear infinite;
    }
    
    .stSpinner::after {
        content: '';
        position: absolute;
        width: 30px;
        height: 30px;
        border: 3px solid transparent;
        border-top: 3px solid var(--solar-cyan);
        border-radius: 50%;
        animation: spinnerRotate 1.5s linear infinite reverse;
    }
    
    @keyframes spinnerRotate {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Enhanced footer with creative styling */
    .main-footer {
        background: var(--background-secondary);
        border: 2px solid var(--border-light);
        border-radius: var(--border-radius-large);
        padding: 2rem;
        margin: 3rem 0 1rem 0;
        text-align: center;
        position: relative;
        overflow: hidden;
        box-shadow: var(--shadow-medium);
        animation: footerSlideIn 0.8s ease-out;
    }
    
    .main-footer::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 2px;
        background: linear-gradient(90deg, 
            var(--solar-blue), 
            var(--solar-cyan), 
            var(--solar-green), 
            var(--solar-yellow));
        z-index: 1;
    }
    
    .main-footer p {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        color: var(--text-secondary);
        margin: 0;
        position: relative;
        z-index: 2;
    }
    
    @keyframes footerSlideIn {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    /* Enhanced responsive design */
    @media (max-width: 1024px) {
        .main-title {
            font-size: clamp(2.2rem, 5vw, 3.5rem);
            margin-bottom: 2rem;
        }
        
        .section-header {
            font-size: 1.1rem;
            padding: 0.8rem 1.5rem;
        }
        
        .metric-value {
            font-size: 2rem;
        }
        
        .stColumns {
            gap: 1.5rem;
        }
        
        .stColumns > div {
            padding: 1.5rem;
        }
    }
    
    @media (max-width: 768px) {
        .main {
            padding: 1rem 0.5rem;
        }
        
        .main-title {
            font-size: clamp(1.8rem, 4vw, 2.8rem);
            margin-bottom: 1.5rem;
        }
        
        .section-header {
            font-size: 1rem;
            padding: 0.7rem 1.2rem;
            margin: 1.5rem 0 1rem 0;
        }
        
        .chart-container,
        .stPlotlyChart {
            padding: 1rem;
            margin: 1.5rem 0;
        }
        
        .glass-card {
            padding: 1.5rem;
            margin: 1rem 0;
        }
        
        .metric-display {
            padding: 1.5rem;
            margin: 0.5rem;
        }
        
        .metric-value {
            font-size: 1.8rem;
        }
        
        .stButton > button {
            padding: 1rem 2rem;
            font-size: 1rem;
        }
    }
    
    @media (max-width: 480px) {
        .main-title {
            font-size: clamp(1.5rem, 3.5vw, 2.2rem);
        }
        
        .section-header {
            font-size: 0.9rem;
            padding: 0.6rem 1rem;
        }
        
        .metric-value {
            font-size: 1.5rem;
        }
        
        .stColumns > div {
            padding: 1rem;
        }
        
        .glass-card {
            padding: 1rem;
        }
        
        .stButton > button {
            padding: 0.8rem 1.5rem;
            font-size: 0.9rem;
        }
    }
    
    /* Enhanced accessibility features */
    @media (prefers-reduced-motion: reduce) {
        * {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
        }
    }
    
    /* Enhanced print styles */
    @media print {
        .stApp {
            background: white;
        }
        
        .stApp::before {
            display: none;
        }
        
        .chart-container,
        .stPlotlyChart {
            border: 2px solid black;
            background: white;
        }
        
        .glass-card {
            border: 1px solid black;
            background: white;
        }
        
        .section-header {
            border: 1px solid black;
            background: white;
        }
    }
    
    /* Enhanced dark mode support */
    @media (prefers-color-scheme: dark) {
        :root {
            --text-primary: #E5E5E5;
            --text-secondary: #B3B3B3;
            --text-tertiary: #8E8E8E;
            --background-primary: #1A1A1A;
            --background-secondary: #2D2D2D;
            --background-glass: rgba(45, 45, 45, 0.95);
            --background-overlay: rgba(26, 26, 26, 0.98);
            --border-color: rgba(255, 255, 255, 0.15);
            --border-light: rgba(255, 255, 255, 0.1);
        }
        
        .main-title {
            background: linear-gradient(135deg, var(--text-primary), var(--text-secondary));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
    }
</style>
""", unsafe_allow_html=True)
            
#end

# Initialize session state
if 'prediction_history' not in st.session_state:
    st.session_state.prediction_history = []
if 'api_status' not in st.session_state:
    st.session_state.api_status = 'unknown'
if 'last_prediction_time' not in st.session_state:
    st.session_state.last_prediction_time = None

# Helper functions
def check_api_status():
    """Check if the API is responding"""
    if USE_DIRECT_MODEL:
        return True
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except requests.RequestException:
        return False


@st.cache_resource
def get_local_predictor():
    from services.predictor import Predictor
    return Predictor()


def predict_direct(prev_demand: float, actual_demand=None) -> dict:
    """Run prediction in-process when API is not deployed."""
    predictor = get_local_predictor()
    result = predictor.predict_now(prev_demand)
    predicted = result["predicted_demand"]

    if predicted > prev_demand:
        result["demand_trend"] = "Rising"
    elif predicted < prev_demand:
        result["demand_trend"] = "Falling"
    else:
        result["demand_trend"] = "Stable"

    if actual_demand is not None and actual_demand > 0:
        error = abs(predicted - actual_demand)
        result["actual_next_demand"] = actual_demand
        result["prediction_error"] = round(error, 2)
        if error < 200:
            result["accuracy"] = "Very Accurate"
        elif error < 500:
            result["accuracy"] = "Moderate"
        else:
            result["accuracy"] = "Needs Improvement"

    return result


def get_forecast_direct(prev_demand: float, hours: int) -> list:
    predictor = get_local_predictor()
    return predictor.predict_horizon(prev_demand, hours=hours)


def get_model_info_direct() -> dict:
    return get_local_predictor().model_info()


def api_get(path: str, **params):
    response = requests.get(f"{API_BASE_URL}{path}", params=params, timeout=15)
    response.raise_for_status()
    return response.json()


def api_post(path: str, payload: dict):
    response = requests.post(f"{API_BASE_URL}{path}", json=payload, timeout=15)
    response.raise_for_status()
    return response.json()


def fetch_latest_demand():
    """Load latest demand from API, fallback to local CSV."""
    try:
        if check_api_status():
            return api_get("/latest-demand")
    except requests.RequestException:
        pass
    df, default, _ = load_demand_data()
    return {
        "prev_demand": default,
        "timestamp": df.index[-1].isoformat() if df is not None else None,
        "source": "local CSV fallback",
    }

def get_status_indicator(status):
    """Get status indicator HTML"""
    if USE_DIRECT_MODEL:
        return '<span class="status-indicator status-online"></span>Model Ready'
    if status:
        return '<span class="status-indicator status-online"></span>API Online'
    return '<span class="status-indicator status-error"></span>API Offline'

def create_gauge_chart(value, title, max_value=50000, color_threshold=None):
    """Create a gauge chart for metrics"""
    if color_threshold is None:
        color_threshold = [0.6, 0.8]
    
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': title, 'font': {'size': 20, 'color': 'white'}},
        delta = {'reference': max_value * 0.7},
        gauge = {
            'axis': {'range': [None, max_value], 'tickcolor': 'white'},
            'bar': {'color': "#4ECDC4"},
            'steps': [
                {'range': [0, max_value * color_threshold[0]], 'color': "rgba(76, 175, 80, 0.3)"},
                {'range': [max_value * color_threshold[0], max_value * color_threshold[1]], 'color': "rgba(255, 152, 0, 0.3)"},
                {'range': [max_value * color_threshold[1], max_value], 'color': "rgba(244, 67, 54, 0.3)"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': max_value * 0.9
            }
        }
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': 'white'},
        height=300
    )
    
    return fig

def create_time_series_chart(df, title="Energy Demand Over Time"):
    """Create an enhanced time series chart"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['PJME_MW'],
        mode='lines',
        name='Actual Demand',
        line=dict(color='#4ECDC4', width=2),
        hovertemplate='<b>Time:</b> %{x}<br><b>Demand:</b> %{y:.0f} MW<extra></extra>'
    ))
    
    # Add moving average if enough data
    if len(df) > 10:
        df['MA'] = df['PJME_MW'].rolling(window=10).mean()
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['MA'],
            mode='lines',
            name='Moving Average',
            line=dict(color='#FF6B6B', width=2, dash='dash'),
            hovertemplate='<b>Time:</b> %{x}<br><b>MA:</b> %{y:.0f} MW<extra></extra>'
        ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=20, color='white')),
        xaxis=dict(title='Time', color='white', gridcolor='rgba(255,255,255,0.1)'),
        yaxis=dict(title='Demand (MW)', color='white', gridcolor='rgba(255,255,255,0.1)'),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        hovermode='x unified',
        showlegend=True,
        legend=dict(bgcolor='rgba(0,0,0,0.5)', font=dict(color='white'))
    )
    
    return fig

def create_error_analysis_chart(history_df):
    """Create an enhanced error analysis chart"""
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Prediction Error Over Time', 'Error Distribution', 
                       'Actual vs Predicted', 'Error by Hour'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Error over time
    fig.add_trace(
        go.Scatter(x=history_df.index, y=history_df['Error'], 
                  mode='lines+markers', name='Error', 
                  line=dict(color='#FF6B6B', width=2)),
        row=1, col=1
    )
    
    # Error distribution
    fig.add_trace(
        go.Histogram(x=history_df['Error'], nbinsx=20, 
                    name='Error Distribution', 
                    marker=dict(color='#4ECDC4', opacity=0.7)),
        row=1, col=2
    )
    
    # Actual vs Predicted
    fig.add_trace(
        go.Scatter(x=history_df['Actual'], y=history_df['Predicted'], 
                  mode='markers', name='Predictions',
                  marker=dict(color='#FFD700', size=8, opacity=0.7)),
        row=2, col=1
    )
    
    # Perfect prediction line
    min_val = min(history_df['Actual'].min(), history_df['Predicted'].min())
    max_val = max(history_df['Actual'].max(), history_df['Predicted'].max())
    fig.add_trace(
        go.Scatter(x=[min_val, max_val], y=[min_val, max_val], 
                  mode='lines', name='Perfect Prediction',
                  line=dict(color='white', dash='dash', width=2)),
        row=2, col=1
    )
    
    # Error by hour
    if 'Hour' in history_df.columns:
        error_by_hour = history_df.groupby('Hour')['Error'].mean()
        fig.add_trace(
            go.Bar(x=error_by_hour.index, y=error_by_hour.values,
                  name='Avg Error by Hour',
                  marker=dict(color='#FF6B6B', opacity=0.7)),
            row=2, col=2
        )
    
    fig.update_layout(
        height=600,
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        title_font=dict(color='white')
    )
    
    # Update all subplot axes
    fig.update_xaxes(color='white', gridcolor='rgba(255,255,255,0.1)')
    fig.update_yaxes(color='white', gridcolor='rgba(255,255,255,0.1)')
    
    return fig

def load_demand_data():
    """Load demand data with error handling"""
    default_prev_demand = 35000.0

    try:
        df = pd.read_csv(DATA_PATH, parse_dates=["Datetime"])
        df.sort_values("Datetime", inplace=True)
        df.set_index("Datetime", inplace=True)
        default_prev_demand = round(float(df["PJME_MW"].iloc[-1]), 2)
        return df, default_prev_demand, None
    except Exception as e:
        return None, default_prev_demand, str(e)

# Main app
def main():
    # Main title with animation
    st.markdown(
        f'<div class="title-logo-wrap">{icon("trend", 48, 0)}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<h1 class="main-title">Smart Grid Energy Demand Predictor</h1>',
        unsafe_allow_html=True,
    )
    
    # Check API status
    api_online = check_api_status()
    st.session_state.api_status = api_online
    
    # Status bar
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div style="text-align: center;">
                {get_status_indicator(api_online)}
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        current_time = datetime.now().strftime("%H:%M:%S")
        st.markdown(f"""
        <div class="metric-card">
            <div style="text-align: center; color: white;">
                <div class="metric-value" style="font-size: 1.5rem;">{current_time}</div>
                <div class="metric-label">Current Time</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        last_update = st.session_state.last_prediction_time
        if last_update:
            time_diff = datetime.now() - last_update
            minutes_ago = int(time_diff.total_seconds() / 60)
            update_text = f"{minutes_ago}m ago" if minutes_ago > 0 else "Just now"
        else:
            update_text = "Never"
        
        st.markdown(f"""
        <div class="metric-card">
            <div style="text-align: center; color: white;">
                <div class="metric-value" style="font-size: 1.5rem;">{update_text}</div>
                <div class="metric-label">Last Prediction</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Sidebar for settings and information
    with st.sidebar:
        st.markdown(sidebar_heading("Settings", "settings"), unsafe_allow_html=True)
        
        # Auto-refresh toggle
        auto_refresh = st.checkbox("Auto-refresh data", value=False)
        if auto_refresh:
            st.markdown(
                alert_html("success", "refresh", "Auto-refresh enabled"),
                unsafe_allow_html=True,
            )
            time.sleep(5)
            st.rerun()
        
        # Prediction settings
        st.markdown("### Prediction Settings")
        show_advanced = st.checkbox("Show Advanced Metrics", value=True)
        
        # System information
        st.markdown(heading("System Info", "chart", level=3), unsafe_allow_html=True)
        st.metric("Total Predictions", len(st.session_state.prediction_history))
        if st.session_state.prediction_history:
            avg_error = np.mean([p.get('error', 0) for p in st.session_state.prediction_history])
            st.metric("Average Error", f"{avg_error:.1f} MW")
    
    # Load data dynamically from API + CSV
    latest_info = fetch_latest_demand()
    default_prev_demand = latest_info["prev_demand"]
    df, _, error_msg = load_demand_data()
    
    if error_msg:
        st.markdown(
            alert_html(
                "warning",
                "warning",
                f"Could not load CSV: {error_msg}<br>Using API/fallback value: {default_prev_demand} MW",
            ),
            unsafe_allow_html=True,
        )
    else:
        src = latest_info.get("source", "dataset")
        ts = latest_info.get("timestamp", "—")
        st.caption(f"Latest demand: **{default_prev_demand:,.0f} MW** from {src} ({ts})")
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown(heading("Current Demand Input", "chart", level=3), unsafe_allow_html=True)
        
        # Enhanced input section
        st.markdown("Enter the previous hour's electricity demand:")
        prev_demand = st.number_input(
            "Previous Hour Demand (MW)", 
            value=default_prev_demand, 
            min_value=0.0, 
            step=100.0,
            help="Enter the electricity demand from the previous hour"
        )
        
        # Gauge chart for current demand
        if prev_demand > 0:
            gauge_fig = create_gauge_chart(prev_demand, "Current Demand Level")
            st.plotly_chart(gauge_fig, use_container_width=True)
        
        # Optional actual demand input
        st.markdown(heading("Validation (Optional)", "target", level=3), unsafe_allow_html=True)
        actual_demand = st.number_input(
            "Actual Next Hour Demand (MW)", 
            min_value=0.0, 
            step=100.0,
            help="Enter the actual demand to validate prediction accuracy"
        )
    
    with col2:
        st.markdown(heading("Historical Data", "trend", level=3), unsafe_allow_html=True)
        
        # Show recent data if available
        if df is not None and len(df) > 0:
            # Display recent trends
            recent_data = df.tail(24)  # Last 24 hours
            time_series_fig = create_time_series_chart(recent_data, "Last 24 Hours")
            st.plotly_chart(time_series_fig, use_container_width=True)
            
            # Quick stats
            col2a, col2b, col2c = st.columns(3)
            with col2a:
                st.markdown(f"""
                <div class="enhanced-metric">
                    <div class="metric-value">{recent_data['PJME_MW'].mean():.0f}</div>
                    <div class="metric-label">Avg Demand</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2b:
                st.markdown(f"""
                <div class="enhanced-metric">
                    <div class="metric-value">{recent_data['PJME_MW'].max():.0f}</div>
                    <div class="metric-label">Peak Demand</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2c:
                st.markdown(f"""
                <div class="enhanced-metric">
                    <div class="metric-value">{recent_data['PJME_MW'].std():.0f}</div>
                    <div class="metric-label">Volatility</div>
                </div>
                """, unsafe_allow_html=True)
    
    # Prediction button with enhanced styling
    st.markdown("---")
    predict_col1, predict_col2, predict_col3 = st.columns([1, 2, 1])
    
    with predict_col2:
        if st.button("🔮 Predict Energy Demand", use_container_width=True):
            if not api_online and not USE_DIRECT_MODEL:
                st.markdown(
                    alert_html(
                        "error",
                        "error",
                        "API is offline. Please check your connection and try again.",
                    ),
                    unsafe_allow_html=True,
                )
            else:
                with st.spinner("Analyzing energy patterns…"):
                    try:
                        if USE_DIRECT_MODEL:
                            result = predict_direct(
                                prev_demand,
                                actual_demand if actual_demand > 0 else None,
                            )
                        else:
                            payload = {}
                            if actual_demand > 0:
                                payload["actual_next_demand"] = actual_demand
                            if prev_demand != default_prev_demand:
                                payload["prev_demand"] = prev_demand
                            result = api_post("/predict", payload)
                        st.session_state.last_prediction_time = datetime.now()
                        prediction_record = {
                            'timestamp': datetime.now(),
                            'prev_demand': result.get('prev_demand', prev_demand),
                            'predicted': result['predicted_demand'],
                            'actual': actual_demand if actual_demand > 0 else None,
                            'error': abs(result['predicted_demand'] - actual_demand) if actual_demand > 0 else None
                        }
                        st.session_state.prediction_history.append(prediction_record)

                        st.markdown(
                            alert_html(
                                "success",
                                "success",
                                f"Prediction successful! Forecasted demand: <strong>{result['predicted_demand']} MW</strong>",
                            ),
                            unsafe_allow_html=True,
                        )

                        st.markdown(heading("Prediction Results", "chart", level=3), unsafe_allow_html=True)
                        pred_gauge = create_gauge_chart(
                            result['predicted_demand'],
                            "Predicted Demand",
                            max_value=60000
                        )
                        st.plotly_chart(pred_gauge, use_container_width=True)

                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.markdown(f"""
                            <div class="enhanced-metric">
                                <div class="metric-value">{result['hour']}</div>
                                <div class="metric-label">Hour</div>
                            </div>
                            """, unsafe_allow_html=True)
                        with col2:
                            st.markdown(f"""
                            <div class="enhanced-metric">
                                <div class="metric-value">{result['day_of_week']}</div>
                                <div class="metric-label">Day</div>
                            </div>
                            """, unsafe_allow_html=True)
                        with col3:
                            weekend_color = "#FF6B6B" if result['is_weekend'] else "#4ECDC4"
                            st.markdown(f"""
                            <div class="enhanced-metric">
                                <div class="metric-value" style="color: {weekend_color};">
                                    {'YES' if result['is_weekend'] else 'NO'}
                                </div>
                                <div class="metric-label">Weekend</div>
                            </div>
                            """, unsafe_allow_html=True)
                        with col4:
                            st.markdown(f"""
                            <div class="enhanced-metric">
                                <div class="metric-value">{result['weather_temp_C']:.1f}°C</div>
                                <div class="metric-label">Temperature</div>
                            </div>
                            """, unsafe_allow_html=True)

                        st.markdown(heading("Trend Analysis", "trend", level=3), unsafe_allow_html=True)
                        trend_color = "#4CAF50" if "rising" in result['demand_trend'].lower() else "#FF9800"
                        st.markdown(f"""
                        <div class="metric-card">
                            <div style="text-align: center; color: {trend_color};">
                                <h3>{icon("forecast", 20, 8, color=trend_color)}{result['demand_trend']}</h3>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                        if "mean_absolute_error" in result:
                            st.markdown(heading("Accuracy Metrics", "target", level=3), unsafe_allow_html=True)
                            acc_col1, acc_col2, acc_col3 = st.columns(3)
                            with acc_col1:
                                st.markdown(f"""
                                <div class="enhanced-metric">
                                    <div class="metric-value">{result['actual_next_demand']}</div>
                                    <div class="metric-label">Actual Demand</div>
                                </div>
                                """, unsafe_allow_html=True)
                            with acc_col2:
                                error_color = "#4CAF50" if abs(result['prediction_error']) < 1000 else "#FF9800"
                                st.markdown(f"""
                                <div class="enhanced-metric">
                                    <div class="metric-value" style="color: {error_color};">
                                        {result['prediction_error']:.0f}
                                    </div>
                                    <div class="metric-label">Error (MW)</div>
                                </div>
                                """, unsafe_allow_html=True)
                            with acc_col3:
                                st.markdown(f"""
                                <div class="enhanced-metric">
                                    <div class="metric-value">{result['mean_absolute_error']:.0f}</div>
                                    <div class="metric-label">MAE (MW)</div>
                                </div>
                                """, unsafe_allow_html=True)

                            accuracy_rating = result['accuracy']
                            if 'Very Accurate' in accuracy_rating:
                                acc_color = "#4CAF50"
                            elif 'Moderate' in accuracy_rating:
                                acc_color = "#FF9800"
                            else:
                                acc_color = "#FF5722"
                            st.markdown(f"""
                            <div class="metric-card">
                                <div style="text-align: center; color: {acc_color};">
                                    <h2>{icon("trophy", 24, 8, color=acc_color)}{accuracy_rating}</h2>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)

                            if show_advanced:
                                st.markdown(heading("Advanced Error Analysis", "chart", level=3), unsafe_allow_html=True)
                                try:
                                    history_df = pd.read_csv(LOG_FILE)
                                    history_df["predicted"] = pd.to_numeric(history_df["predicted"], errors="coerce")
                                    history_df["actual"] = pd.to_numeric(history_df["actual"], errors="coerce")
                                    history_df = history_df.dropna(subset=["predicted", "actual"])
                                    history_df["Predicted"] = history_df["predicted"]
                                    history_df["Actual"] = history_df["actual"]
                                    history_df["Error"] = abs(history_df["Predicted"] - history_df["Actual"])
                                    if "hour" in history_df.columns:
                                        history_df["Hour"] = history_df["hour"]
                                    error_fig = create_error_analysis_chart(history_df)
                                    st.plotly_chart(error_fig, use_container_width=True)
                                    st.markdown(heading("Statistical Summary", "chart", level=4), unsafe_allow_html=True)
                                    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
                                    with stat_col1:
                                        st.metric("Mean Error", f"{history_df['Error'].mean():.0f} MW")
                                    with stat_col2:
                                        st.metric("Std Error", f"{history_df['Error'].std():.0f} MW")
                                    with stat_col3:
                                        st.metric("Max Error", f"{history_df['Error'].max():.0f} MW")
                                    with stat_col4:
                                        st.metric("Min Error", f"{history_df['Error'].min():.0f} MW")
                                except Exception as e:
                                    st.warning(f"Could not load detailed error analysis: {e}")

                    except requests.RequestException as e:
                        st.markdown(
                            alert_html("error", "error", f"Connection Error: {str(e)}"),
                            unsafe_allow_html=True,
                        )
                    except Exception as e:
                        st.markdown(
                            alert_html("error", "error", f"Error: {str(e)}"),
                            unsafe_allow_html=True,
                        )
    
    # Prediction history section
    if st.session_state.prediction_history:
        st.markdown("---")
        st.markdown(heading("Recent Predictions", "history", level=3), unsafe_allow_html=True)
        
        # Create a DataFrame from prediction history
        history_data = []
        for pred in st.session_state.prediction_history[-10:]:  # Show last 10 predictions
            history_data.append({
                'Time': pred['timestamp'].strftime('%H:%M:%S'),
                'Previous': f"{pred['prev_demand']:.0f} MW",
                'Predicted': f"{pred['predicted']:.0f} MW",
                'Actual': f"{pred['actual']:.0f} MW" if pred['actual'] else "N/A",
                'Error': f"{pred['error']:.0f} MW" if pred['error'] else "N/A"
            })
        
        if history_data:
            history_df = pd.DataFrame(history_data)
            
            # Style the dataframe
            st.dataframe(
                history_df,
                use_container_width=True,
                height=300
            )
            
            # Quick statistics
            if len([p for p in st.session_state.prediction_history if p['error'] is not None]) > 0:
                errors = [p['error'] for p in st.session_state.prediction_history if p['error'] is not None]
                
                quick_col1, quick_col2, quick_col3 = st.columns(3)
                with quick_col1:
                    st.markdown(f"""
                    <div class="enhanced-metric">
                        <div class="metric-value">{np.mean(errors):.0f}</div>
                        <div class="metric-label">Avg Error (MW)</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with quick_col2:
                    st.markdown(f"""
                    <div class="enhanced-metric">
                        <div class="metric-value">{np.min(errors):.0f}</div>
                        <div class="metric-label">Best Error (MW)</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with quick_col3:
                    accuracy_pct = (1 - np.mean(errors) / np.mean([p['predicted'] for p in st.session_state.prediction_history if p['predicted']])) * 100
                    st.markdown(f"""
                    <div class="enhanced-metric">
                        <div class="metric-value">{accuracy_pct:.1f}%</div>
                        <div class="metric-label">Accuracy</div>
                    </div>
                    """, unsafe_allow_html=True)
    
    # Advanced features section
    if show_advanced:
        st.markdown("---")
        st.markdown(heading("Advanced Features", "lab", level=3), unsafe_allow_html=True)
        
        tab1, tab2, tab3, tab4 = st.tabs([
            "Data Analysis",
            "Model Insights",
            "Settings",
            "Forecasting",
        ])
        
        with tab1:
            st.markdown("#### Data Quality Assessment")
            
            if df is not None:
                # Data quality metrics
                data_col1, data_col2, data_col3 = st.columns(3)
                
                with data_col1:
                    completeness = (len(df) - df['PJME_MW'].isna().sum()) / len(df) * 100
                    st.markdown(f"""
                    <div class="enhanced-metric">
                        <div class="metric-value">{completeness:.1f}%</div>
                        <div class="metric-label">Data Completeness</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with data_col2:
                    variance = df['PJME_MW'].var()
                    st.markdown(f"""
                    <div class="enhanced-metric">
                        <div class="metric-value">{variance:.0f}</div>
                        <div class="metric-label">Variance</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with data_col3:
                    outliers = len(df[np.abs(df['PJME_MW'] - df['PJME_MW'].mean()) > 2 * df['PJME_MW'].std()])
                    st.markdown(f"""
                    <div class="enhanced-metric">
                        <div class="metric-value">{outliers}</div>
                        <div class="metric-label">Outliers</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Data distribution
                st.markdown("#### Demand Distribution")
                dist_fig = px.histogram(df, x='PJME_MW', nbins=50, title="Demand Distribution")
                dist_fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white')
                )
                st.plotly_chart(dist_fig, use_container_width=True)
        
        with tab2:
            st.markdown("#### Model Performance Insights")
            if api_online or USE_DIRECT_MODEL:
                try:
                    info = get_model_info_direct() if USE_DIRECT_MODEL else api_get("/model/info")
                    st.metric("Training MAE", f"{info.get('training_mae', 'N/A')} MW")
                    st.caption(f"Model: {info.get('model_type')} · Trained: {info.get('trained_at', 'unknown')}")

                    importance = info.get("feature_importance", {})
                    if importance:
                        labels = {
                            "hour": "Hour of Day",
                            "dayofweek": "Day of Week",
                            "prev_demand": "Previous Demand",
                            "is_weekend": "Is Weekend",
                            "temperature": "Temperature",
                        }
                        features = [labels.get(k, k) for k in importance.keys()]
                        scores = list(importance.values())
                        importance_fig = px.bar(
                            x=features, y=scores,
                            title="Feature Importance (from trained model)",
                            labels={"x": "Feature", "y": "Importance"},
                            color=scores,
                            color_continuous_scale="Viridis",
                        )
                        importance_fig.update_layout(
                            paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="white"),
                            showlegend=False,
                        )
                        st.plotly_chart(importance_fig, use_container_width=True)
                except requests.RequestException as exc:
                    st.error(f"Could not load model info: {exc}")
            else:
                st.warning("Start the API to view live model insights.")

        with tab3:
            st.markdown("#### System Configuration")
            st.text_input("API URL", value=API_BASE_URL, disabled=True)
            if USE_DIRECT_MODEL:
                st.caption("Running in embedded model mode (no separate API).")
            try:
                if USE_DIRECT_MODEL:
                    from services.weather import get_current_temperature
                    st.metric("Live Temperature", f"{get_current_temperature():.1f} °C")
                elif api_online:
                    weather = api_get("/weather/current")
                    st.metric("Live Temperature", f"{weather['temperature_c']:.1f} °C")
            except Exception:
                pass
            st.info("Configuration is loaded from environment variables (see `.env.example`).")

        with tab4:
            st.markdown("#### Extended Forecasting")
            forecast_hours = st.slider("Forecast Hours Ahead", 1, 24, 6)

            if st.button("Generate Extended Forecast"):
                if not api_online and not USE_DIRECT_MODEL:
                    st.error("API is offline.")
                else:
                    try:
                        if USE_DIRECT_MODEL:
                            base = prev_demand if prev_demand != default_prev_demand else default_prev_demand
                            forecasts = get_forecast_direct(base, forecast_hours)
                            forecast_df = pd.DataFrame(forecasts)
                        else:
                            params = {"hours": forecast_hours}
                            if prev_demand != default_prev_demand:
                                params["prev_demand"] = prev_demand
                            data = api_get("/forecast", **params)
                            forecast_df = pd.DataFrame(data["forecasts"])
                        forecast_df["label"] = forecast_df["step"].apply(lambda s: f"+{s}h")

                        forecast_fig = go.Figure()
                        forecast_fig.add_trace(go.Scatter(
                            x=forecast_df["label"],
                            y=forecast_df["predicted_demand"],
                            mode="lines+markers",
                            name="Forecast",
                            line=dict(color="#4ECDC4", width=3),
                        ))
                        forecast_fig.update_layout(
                            title="Multi-Hour Demand Forecast (model + live weather)",
                            xaxis_title="Time Ahead",
                            yaxis_title="Demand (MW)",
                            paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="white"),
                        )
                        st.plotly_chart(forecast_fig, use_container_width=True)
                        st.dataframe(
                            forecast_df[[
                                "label", "predicted_demand", "weather_temp_C",
                                "hour", "is_weekend", "prev_demand",
                            ]].rename(columns={
                                "label": "Step",
                                "predicted_demand": "Predicted (MW)",
                                "weather_temp_C": "Temp (°C)",
                                "prev_demand": "Prev Demand (MW)",
                            }),
                            use_container_width=True,
                        )
                    except requests.RequestException as exc:
                        st.error(f"Forecast failed: {exc}")
    
    # Footer with system information
    st.markdown("---")
    footer_col1, footer_col2, footer_col3 = st.columns(3)
    
    with footer_col1:
        st.markdown(f"""
        <div style="text-align: center; color: rgba(255,255,255,0.7);">
            <small class="footer-brand">{icon("energy", 14, 6)}Smart Grid Analytics v2.0</small>
        </div>
        """, unsafe_allow_html=True)
    
    with footer_col2:
        st.markdown(f"""
        <div style="text-align: center; color: rgba(255,255,255,0.7);">
            <small class="footer-brand">{icon("cpu", 14, 6)}Powered by AI & Machine Learning</small>
        </div>
        """, unsafe_allow_html=True)
    
    with footer_col3:
        st.markdown(f"""
        <div style="text-align: center; color: rgba(255,255,255,0.7);">
            <small class="footer-brand">{icon("globe", 14, 6)}Real-time Energy Forecasting</small>
        </div>
        """, unsafe_allow_html=True)
    
    # Auto-refresh functionality
    if auto_refresh:
        time.sleep(30)  # Refresh every 30 seconds
        st.rerun()

# Additional utility functions
def create_real_time_dashboard():
    """Create a real-time monitoring dashboard"""
    # This would integrate with actual real-time data sources
    pass

def export_predictions():
    """Export prediction history to CSV"""
    if st.session_state.prediction_history:
        df = pd.DataFrame(st.session_state.prediction_history)
        return df.to_csv(index=False)
    return None

def generate_report():
    """Generate a comprehensive prediction report"""
    # This would create a detailed PDF report
    pass

# Run the main application
if __name__ == "__main__":
    main()