import os
import asyncio
from dotenv import load_dotenv
from browser_use.llm import ChatOpenAI
from browser_use import Agent, BrowserSession, BrowserConfig

import json, urllib.request

load_dotenv()

SC_EMAIL = os.getenv("SC_EMAIL")
SC_PASSWORD = os.getenv("SC_PASSWORD")

def get_cdp_ws_url(port=9222):
    """Returns ws://127.0.0.1:<port>/devtools/browser/<id> from Chrome's CDP endpoint."""
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=2) as r:
        data = json.load(r)
        return data["webSocketDebuggerUrl"]

ws_url = get_cdp_ws_url(9222)          # <-- auto-discovers the changing ID
browser_session = BrowserSession(cdp_url=ws_url)

llm = ChatOpenAI(model="gpt-5")

# Attach to the Chrome you launched in step 1 (CDP on port 9222)
browser_session = BrowserSession(
    cdp_url=ws_url
)

async def main():
    agent = Agent(
        task=(
            "Go to https://jobs.standardchartered.com/job/New-York-2026-Intern-Markets-US/828055802/?feedId=363857&utm_source=HSEmail&utm_campaign=US and apply to the position using my information. "
            "Name: Jason Card, College: Cornell University, Year: 2027. "
            "If login is required, use the existing browser session; do not ask for or log credentials."
        ),
        llm=llm,
        browser_session=browser_session,
    )
    # NOTE: SC_EMAIL and SC_PASSWORD are available here if YOU handle login
    # outside the LLM (e.g., pre-login step), but they are NOT passed to the Agent.
    result = await agent.run()
    print(result.final_result())

if __name__ == "__main__":
    asyncio.run(main())

# To run this script, you need to have Google Chrome running with remote debugging enabled.
# PROFILE="$HOME/.config/browseruse/profiles/default-google-chrome"
# /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
#   --remote-debugging-port=9222 \
#   --user-data-dir="$PROFILE" \
#   --profile-directory=Default