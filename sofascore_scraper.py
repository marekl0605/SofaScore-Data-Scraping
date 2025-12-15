import asyncio
from playwright.async_api import async_playwright

async def scrape_team_matches(team_url, team_name, opponent_name=None):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        try:
            await page.goto(team_url)
            await page.wait_for_load_state('networkidle')
            # Click the Matches tab
            await page.click('text=Matches')
            await page.wait_for_timeout(2000)
            match_links = await page.query_selector_all('a[href*="/football/match/"]')
            matches = []
            for link in match_links[:10]:  # take more to be safe
                text = await link.inner_text()
                if opponent_name and opponent_name not in text:
                    continue
                # parse text
                parts = text.split(' - ')
                if len(parts) == 2:
                    left = parts[0].strip()
                    right = parts[1].strip()
                    # left = 'RB Leipzig 6'
                    # right = '0 Eintracht Frankfurt'
                    left_parts = left.split()
                    score1 = left_parts[-1]
                    team1 = ' '.join(left_parts[:-1])
                    right_parts = right.split()
                    score2 = right_parts[0]
                    team2 = ' '.join(right_parts[1:])
                    matches.append({
                        'team1': team1,
                        'score1': score1,
                        'team2': team2,
                        'score2': score2,
                        'date': 'N/A'  # date parsing omitted for simplicity
                    })
                if len(matches) >= 3:
                    break
            return matches[:3]
        except Exception as e:
            print(f"Error scraping {team_name}: {e}")
            return []
        finally:
            await browser.close()

async def main():
    rb_leipzig_url = "https://www.sofascore.com/team/football/rb-leipzig/36360"
    union_berlin_url = "https://www.sofascore.com/team/football/1-fc-union-berlin/36361"
    
    rb_matches = await scrape_team_matches(rb_leipzig_url, "RB Leipzig")
    union_matches = await scrape_team_matches(union_berlin_url, "Union Berlin")
    h2h_matches = await scrape_team_matches(rb_leipzig_url, "RB Leipzig", "Union Berlin")
    
    print("Last 3 matches for RB Leipzig:")
    for match in rb_matches:
        print(f"{match['team1']} {match['score1']} - {match['score2']} {match['team2']}")
    
    print("\nLast 3 matches for Union Berlin:")
    for match in union_matches:
        print(f"{match['team1']} {match['score1']} - {match['score2']} {match['team2']}")
    
    print("\nLast 3 head-to-head matches:")
    for match in h2h_matches:
        print(f"{match['team1']} {match['score1']} - {match['score2']} {match['team2']}")

if __name__ == "__main__":
    asyncio.run(main())