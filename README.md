This capstone project falls under the "Agent for Good" category, focusing on leveraging autonomous AI agents to address real-world social and environmental challenges. EcoGuardian is an AI-powered multi-agent system designed to monitor local environmental issues (like illegal dumping, deforestation, or pollution) in underserved communities, crowdsource reports from citizens, analyze data in real-time, and coordinate responses with local authorities or NGOs. It empowers communities to protect their ecosystems without relying on expensive infrastructure, promoting sustainability and equity.

The problem we're tackling is the lack of accessible, real-time environmental monitoring in underserved and rural communities, where issues like illegal waste dumping, small-scale deforestation, or water pollution often go unnoticed until they cause irreversible damage. Traditional monitoring relies on satellites or government patrols, which are costly, infrequent, and biased toward urban areas—leaving marginalized communities vulnerable to health risks, biodiversity loss, and economic impacts from degraded resources.
This is an important problem because climate change exacerbates these issues, affecting billions globally (e.g., over 2.4 billion people lack access to clean water, per UN reports). It's interesting as it combines tech with social good: empowering locals to act as "eyes on the ground" while AI handles the heavy lifting, democratizing conservation and potentially scaling to global impact.

Agents are the ideal solution because environmental threats require autonomous, proactive handling—human oversight alone can't process vast data streams 24/7 or respond instantly. Unlike static scripts or apps, agents can reason, adapt, and collaborate: one agent gathers data, another analyzes it, and a third takes action (e.g., sending alerts). This multi-agent approach mimics a "team" that's efficient, scalable, and resilient, reducing human error and enabling real-time decision-making in dynamic scenarios like evolving pollution events. Traditional tools fall short in autonomy, but agents excel at integrating diverse inputs (e.g., user reports + sensor data) for holistic solutions.

The overall architecture is a multi-agent system built on a coordinator framework:

Input Layer: Crowdsourced reports via a simple web/SMS interface (users text photos or descriptions of issues).
Agent Network:
Data Collector Agent: Gathers inputs from users, open APIs (e.g., weather data), and social media scans for keywords like "illegal dumping."
Analysis Agent: Uses AI to process images/text for threat detection (e.g., classifying pollution types via computer vision) and assesses severity based on location/impact models.
Response Agent: Generates action plans, like notifying local NGOs or authorities, and suggests community fixes (e.g., "Organize a cleanup event").

Output Layer: Dashboards for users/authorities, with automated reports and progress tracking.
Core Coordinator: A central agent (powered by LLM reasoning) that orchestrates the others, handles conflicts, and learns from past incidents for better future responses.

This setup ensures modularity—agents can be swapped or scaled—and focuses on ethical AI (e.g., privacy in user data).

I started by prototyping in Python, using LangChain for the agent framework to define roles, tools, and workflows. For the LLM backbone, I integrated the Grok API  for reasoning and natural language processing—it's great for handling complex queries like "Assess pollution impact." Computer vision came from OpenCV for basic image analysis, with potential Hugging Face models for classification. User input integration used Twilio for SMS and a Streamlit web app for the dashboard. Data storage was via SQLite for simplicity, with Google Maps API for geo-tagging. Testing involved simulated scenarios with mock data, ensuring agents communicate via shared memory. 
