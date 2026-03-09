# CHE-21: Social Media Automation Hub - Walkthrough

## Narrative Summary

**The Problem**: Content creators and social media managers often struggle with the manual lifecycle of content production—from identifying trends across multiple platforms to generating high-quality media and distributing it to various social networks. This fragmentation leads to inefficiency and inconsistent posting schedules.

**The Solution**: The **Social Media Automation Hub** provides a unified system to automate this entire workflow. By integrating trend discovery, AI-powered content generation, and a modular distribution system, it enables users to manage their social media presence from a single dashboard. The hub leverages FastAPI for high-performance orchestration, PostgreSQL for reliable data persistence, and Gemini AI for generating viral content and scripts.

**Key Changes**:
- **Trend Discovery Engine**: Automated fetching of trends from X, YouTube, TikTok, and Instagram, providing a continuous stream of inspiration.
- **AI Generation Service**: Seamless integration with Gemini AI to transform ideas into ready-to-post captions and video scripts.
- **Modular Plugin System**: A flexible distribution layer that allows simultaneous posting to X, Meta (Facebook/Instagram), TikTok, and YouTube via dedicated platform plugins.
- **Centralized Dashboard**: A clean, web-based UI for managing the "Idea List," allowing users to approve content for generation and track its status from DRAFT to COMPLETE.

---

## 🎬 Visual Storyboard

1. **Dashboard Landing**:
   ![Dashboard Landing](./walkthrough/screenshots/01_dashboard_landing.png)
   *The main dashboard displays the curated Idea List. New ideas can be added manually or discovered via trends.*

2. **Idea Approval**:
   ![Idea Approved](./walkthrough/screenshots/02_idea_approved.png)
   *Users can approve ideas with a single click, triggering the AI generation and multi-platform distribution workflow.*

---

## Technical Implementation Details

- **Backend**: FastAPI with SQLModel (SQLAlchemy + Pydantic).
- **Database**: PostgreSQL (Dockerized) with SQLAlchemy migrations.
- **AI**: Gemini API integration for text and script generation.
- **Distribution**: Modular plugin architecture for extensible social media integrations.
- **Infrastructure**: Docker Compose orchestration for FastAPI, PostgreSQL, and n8n.
