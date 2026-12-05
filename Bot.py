import discord

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = discord.Client(intents=intents)

ID_SALON = "IDchannel"
ID_MESSAGE = "MessageID"
ID_ROLE = "RoleID"

gh = discord.Embed(
    title="My Github",
    description="https://github.com/SupItsYounes",
    color=discord.Color.blue()
)



class Client(discord.Client):
    
    
    async def on_raw_reaction_add(self, payload):
        
        if payload.user_id == self.user.id:
            return
        
        if (
            payload.channel_id == ID_SALON
            and payload.message_id == ID_MESSAGE
            and str(payload.emoji) == '✅'
        ):

            guild = self.get_guild(payload.guild_id)
            if guild is None:
                return
            
            role = guild.get_role(ID_ROLE)
            member = payload.member or await guild.fetch_member(payload.user_id)

            if role and member:
                await member.add_roles(role)
                print("Succes ")
    
    
    async def on_ready(self):
        print(f'hello {self.user}!')

    
    async def on_message(self, message):
        if message.author == self.user:
            return
        
        
        if message.content.startswith('!gh'):
             
            await message.channel.send(embed=gh)


client = Client(intents=intents)
client.run('YourBotToken')
