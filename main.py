import discord
import random
import asyncio

reaction_time_min = 5
reaction_time_max = 10

giveaway_bot_ids = [
    294882584201003009, #giveawaybot
    1539636457067774073, #dyno
    1496650133297827930, #MDM
    275813801792634880, #zira
    235148962103951360, #carlbot
]

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as', self.user)

    async def on_message(self, message):
        if message.author.id == 530082442967646230: # Giveaway Boat 
            if message.components:
                for component in message.components:
                    for item in component.children:
                        if isinstance(item, discord.Button):
                            try:
                                x = int(item.label)
                                await asyncio.sleep(random.uniform(reaction_time_min, reaction_time_max))
                                await item.click()
                                return
                            except (ValueError, TypeError):
                                pass       

        if message.author.id in giveaway_bot_ids: #from list
            if message.components:
                for component in message.components:
                    for item in component.children:
                        if isinstance(item, discord.Button):
                            if str(item.emoji) == "🎉":
                                await asyncio.sleep(random.uniform(reaction_time_min, reaction_time_max))
                                await item.click()
                                return

client = MyClient()
client.run('YOUR DISCORD USER TOKEN')