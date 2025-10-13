<h1 align="center">🧠 LangChain + LangGraph Agent Example</h1>

<p align="center">
A minimal demonstration of using a <b>LangGraph ReAct agent</b> with a <b>LangChain-compatible tool</b> to retrieve customer data from a <code>pandas</code> DataFrame.
</p>

<hr>

<h2>📋 Project Overview</h2>

<p>
This example shows how to:
</p>

<ol>
  <li>Define a Python function that retrieves customer information from a table given a customer's name.</li>
  <li>Convert that function into a <b>LangChain tool</b> using the <code>@tool</code> decorator.</li>
  <li>Integrate it with a <b>LangGraph ReAct agent</b> powered by <b>ChatOpenAI (GPT-4o-mini)</b>.</li>
</ol>

<hr>
<h2>🏆 Achievement: Building a Data-Driven Customer Insights Agent</h2>

<p>
This project was developed as a <b>Proof of Concept (PoC)</b> for a SaaS company aiming to help employees across all departments make
<b>data-informed decisions</b> using natural language.
The goal was to empower <b>Customer Success Managers (CSMs)</b> to retrieve customer data intelligently without the need for technical SQL knowledge.
</p>

<hr>

<h3>🎯 Objective</h3>
<p>
To create a functional prototype of an AI-driven application that integrates <b>LangChain agents</b> and <b>custom tools</b>
to extract and summarize customer insights from a structured <code>pandas</code> DataFrame.
</p>

<hr>

<h3>⚙️ Implementation Highlights</h3>
<ul>
  <li>🧾 <b>Data Layer:</b> Designed a mock customer database using <code>pandas</code> to simulate company records, including name, city, phone, and total purchases.</li>
  <li>🔧 <b>Custom Tool Development:</b> Defined a Python function <code>retrieve_customer_info()</code> and converted it into a LangChain-compatible tool using the <code>@tool</code> decorator.</li>
  <li>🧠 <b>Agent Integration:</b> Integrated the tool into a <b>LangGraph ReAct Agent</b> capable of reasoning, choosing tools, and returning contextual results.</li>
  <li>🤖 <b>LLM Connection:</b> Connected the workflow to <b>OpenAI's GPT-4o-mini</b> model via <code>langchain_openai.ChatOpenAI</code>, enabling human-like interaction with company data.</li>
  <li>💬 <b>Natural Language Queries:</b> Users can type prompts like “Summarize the profile for customer Anas” or “Find details about Mohammed’s total purchases.”</li>
  <li>🚀 <b>Outcome:</b> Delivered a working PoC demonstrating how <b>LLM-powered agents</b> can act as an intelligent interface between business users and structured data.</li>
</ul>

<hr>

<h3>🧰 Key Technologies Used</h3>
<ul>
  <li>Python</li>
  <li>Pandas</li>
  <li>LangChain</li>
  <li>LangGraph</li>
  <li>OpenAI GPT-4o-mini</li>
  <li>ReAct Agent Framework</li>
</ul>

<hr>

<h3>📊 Result Summary</h3>
<p>
Successfully built an <b>AI-powered customer data interface</b> that bridges the gap between business teams and data systems,
highlighting the potential of <b>LLM-driven data analytics tools</b> in modern SaaS environments.
</p>

<h2>⚙️ Installation</h2>

<p>Make sure you have the following dependencies installed:</p>

```bash
pip install pandas langchain langchain-openai langgraph


