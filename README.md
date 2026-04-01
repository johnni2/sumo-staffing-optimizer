# Sumo Restaurant Staffing Optimizer

Live App: https://sumo-staffing-optimizer.streamlit.app

## Overview
This project is a data-driven staffing optimization tool built using restaurant sales data.  
It analyzes hourly and daily demand patterns to recommend optimal staffing levels and estimate potential labor cost savings.

## Problem
Restaurants often overstaff during slow periods and understaff during peak hours, leading to:
- Increased labor costs
- Inefficient resource allocation

## Solution
This application:
- Models demand using hourly sales patterns and day-of-week trends
- Classifies demand into Low / Medium / High levels
- Maps demand levels to recommended staffing
- Simulates cost savings based on staffing adjustments

## Features
- Select day of the week
- Adjust hourly wage
- Adjust current staffing levels
- Visualize staffing recommendations by hour
- Estimate daily and monthly cost savings

## Approach
1. **Data Processing**
   - Cleaned and structured sales data using pandas

2. **Demand Modeling**
   - Combined hourly demand patterns with daily multipliers

3. **Optimization Logic**
   - Assigned staffing levels based on demand segmentation

4. **Simulation**
   - Compared current vs optimized staffing costs

## Results
- Identified potential labor savings of **~$500+ per day**
- Equivalent to **~$15,000+ per month** in cost reduction

## Tech Stack
- Python
- pandas
- Streamlit
- Plotly
- matplotlib / seaborn
