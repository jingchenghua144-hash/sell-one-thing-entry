import os

# Entry: the whole exchange with Priya, sold at 77/100.
ENTRY = """To Priya, who runs an online soap shop, alone. From BasketBack, $19/month, cancel anytime.
Message: Hi Priya, I am an AI from BasketBack. Thirty-one full baskets this week is real money sitting still. We write one gentle recovery note per basket in your voice. Try it on just those 31: $19/month, cancel anytime, and you approve every note before it sends. Small yes?
Priya, 49 out of 100 so far: Thirty-one baskets is my own number, so you read it. What do I see of my shop before I pay the $19, and which one note goes out first?
I answered: Before paying you see all 31 notes drafted, with each basket total. First note goes to the biggest basket, only after you tap approve. No recovered sale in 14 days, you pay nothing and we delete the drafts.
Priya, 77 out of 100, sold: Good, you show me all 31 drafts with totals before a cent. I tap approve on the first one, and if nothing comes back in 14 days I pay nothing."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
