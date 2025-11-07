import discord
from discord.ext import commands
from discord import app_commands
from discord.ui import View, Button, Select, Modal, TextInput

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# الرتب التي يمكنها استخدام البوت لتقديم طلب
ALLOWED_ROLES = [
    "⭐┆مـسـؤول الـمـقـابـلات",
    "🏴┆مـسـؤول الـمـقـابـلات",
    "💀┆مـسـؤول الـمـقـابـلات",
    "😈┆مـسـؤول الـمـقـابـلات",
    "الاداره الــعــلــيــا"
]
# الرتبة التي تملك صلاحية قبول / رفض الطلب
ADMIN_ROLE_NAME = "ぃ〡𝐑𝐨𝐥𝐞𝐬 𝐌𝐚𝐧𝐚𝐠𝐞𝐫"

# قناة مراجعة الطلبات
REVIEW_CHANNEL_NAME = "💾〢・مراجعة・رتـبـة"

# الصورة أو الـ GIF (تقدر تغير الرابط)
EMBED_IMAGE_URL = "https://cdn.discordapp.com/attachments/1417882690794815538/1436459931262783528/512.png?ex=690faf0f&is=690e5d8f&hm=0d756832a0310b15068087dfc4713b03539a20d3c206f71d577dc7f7bc8964db&"

ROLE_STRUCTURE = {
    "🎖️ عساكر": {
        "وزارة الداخلية": {
            "👮┆مـنـسـوبـي وزارة الـداخـلـيـة": [
                "👨‍✈️┆جـنـدي", "▬┆جـنـدي اول", "︽┆نـائب عـريـف", "︽▬┆عـريـف",
                "︽︽┆رئـيـس عـرفـاء", "⭐┆مـلازم", "⭐⭐┆مـلازم اول", "⭐⭐⭐┆نـقـيـب",
                "🦅┆رائـد", "🦅⭐┆مـقـدم", "🦅⭐⭐┆عـقـيـد", "🦅⭐⭐⭐┆عـمـيـد",
                "🦅⚔️┆لـواء", "🦅⭐⚔️┆فـريـق", "🦅⭐⭐⚔️┆فـريـق اول", "↬🧑‍✈️🦅⚔️🌾┆المـشـير"
            ]
        },
        "وزارة الدفاع": {
            "💂┆مـنـسـوبـي وزارة الـدفـاع": [
                "👨‍✈️┆جـنـدي", "▬┆جـنـدي اول", "︽┆نـائب عـريـف", "︽▬┆عـريـف",
                "︽︽┆رئـيـس عـرفـاء", "⭐┆مـلازم", "⭐⭐┆مـلازم اول", "⭐⭐⭐┆نـقـيـب",
                "🦅┆رائـد", "🦅⭐┆مـقـدم", "🦅⭐⭐┆عـقـيـد", "🦅⭐⭐⭐┆عـمـيـد",
                "🦅⚔️┆لـواء", "🦅⭐⚔️┆فـريـق", "🦅⭐⭐⚔️┆فـريـق اول", "↬🧑‍✈️🦅⚔️🌾┆المـشـير"
            ]
        },
        "جهاز مكافحة الارهاب": {
            "🦅┆مـنـسـوبـي جـهـاز مـكـافـحـة الأرهـاب": [
                "👨‍✈️┆جـنـدي", "▬┆جـنـدي اول", "︽┆نـائب عـريـف", "︽▬┆عـريـف",
                "︽︽┆رئـيـس عـرفـاء", "⭐┆مـلازم", "⭐⭐┆مـلازم اول", "⭐⭐⭐┆نـقـيـب",
                "🦅┆رائـد", "🦅⭐┆مـقـدم", "🦅⭐⭐┆عـقـيـد", "🦅⭐⭐⭐┆عـمـيـد",
                "🦅⚔️┆لـواء", "🦅⭐⚔️┆فـريـق", "🦅⭐⭐⚔️┆فـريـق اول", "↬🧑‍✈️🦅⚔️🌾┆المـشـير"
            ]
        }
    },
    "💀 عصابات": {
        "😈┆𝐆𝐫𝐨𝐯𝐞 𝐒𝐭𝐫𝐞𝐚𝐭": {
            "😈┆𝐆𝐫𝐨𝐯𝐞 𝐒𝐭𝐫𝐞𝐚𝐭": ["😈┆𝐆𝐫𝐨𝐯𝐞 𝐒𝐭𝐫𝐞𝐚𝐭 𝐌𝐞𝐦𝐛𝐞𝐫"]
        },
        "💀┆𝐓𝐡𝐞 𝐋𝐨𝐬𝐭 𝐌𝐂": {
            "💀┆𝐓𝐡𝐞 𝐋𝐨𝐬𝐭 𝐌𝐂": ["💀┆𝐓𝐡𝐞 𝐋𝐨𝐬𝐭 𝐌𝐂 𝐌𝐞𝐦𝐛𝐞𝐫"]
        },
        "🏴┆𝐁𝐥𝐚𝐜𝐤 𝐌𝐚𝐫𝐤𝐞𝐭": {
            "🏴┆𝐁𝐥𝐚𝐜𝐤 𝐌𝐚𝐫𝐤𝐞𝐭": ["🏴┆𝐁𝐥𝐚𝐜𝐤 𝐌𝐚𝐫𝐤𝐞𝐭 𝐌𝐞𝐦𝐛𝐞𝐫"]
        }
    },
    "🏛️ مسؤولين": {
        "العساكر": {
            "⭐┆مـسـؤول": [
                "⭐┆مـسـؤول الأنـضـبـاط", "⭐┆مـركـز الـعـمـلـيـات",
                "⭐┆صـقـور الـجـو الـعـراقـي", "⭐┆مـسـؤول الـشـكـاوي",
                "⭐┆مـسـؤول الـتـدريـب الـمـيـدانـي", "⭐┆مـسـؤول الـمـقـابـلات"
            ]
        },
    }
}

# ===== Modal =====
class IDModal(Modal, title="إدخال معرف المستخدم"):
    user_id = TextInput(label="أدخل الـ ID الخاص بك", placeholder="مثلاً: 123456789012345678", required=True)

    def __init__(self, category, department, subcategory, rank):
        super().__init__()
        self.category = category
        self.department = department
        self.subcategory = subcategory
        self.rank = rank

    async def on_submit(self, interaction: discord.Interaction):
        review_channel = discord.utils.get(interaction.guild.text_channels, name=REVIEW_CHANNEL_NAME)
        if not review_channel:
            await interaction.response.send_message("⚠️ لم يتم العثور على قناة المراجعة.", ephemeral=True)
            return

        embed = discord.Embed(
            title="📩 طلب رتبة جديد",
            description=(
                f"👤 **المستخدم:** {interaction.user.mention}\n"
                f"🪪 **ID:** `{self.user_id.value}`\n"
                f"🏷️ **النوع:** {self.category}\n"
                f"🏛️ **القسم:** {self.department}\n"
                f"📋 **الفرع:** {self.subcategory}\n"
                f"🎖️ **الرتبة المطلوبة:** {self.rank}"
            ),
            color=0x00ff88
        )
        embed.set_image(url=EMBED_IMAGE_URL)
        embed.set_footer(text="يرجى من الإدارة مراجعة الطلب والموافقة أو الرفض")

        approve_button = Button(label="✅ قبول الطلب", style=discord.ButtonStyle.success)
        reject_button = Button(label="❌ رفض الطلب", style=discord.ButtonStyle.danger)

        async def approve_callback(inter):
            if discord.utils.get(inter.user.roles, name=ADMIN_ROLE_NAME) is None:
                await inter.response.send_message("❌ هذا الزر مخصص للإدارة العليا فقط.", ephemeral=True)
                return

            member = interaction.guild.get_member(int(self.user_id.value))
            if not member:
                await inter.response.send_message("⚠️ لم يتم العثور على المستخدم بالـ ID المدخل.", ephemeral=True)
                return

            roles_to_give = [self.subcategory, self.rank]
            for role_name in roles_to_give:
                role = discord.utils.get(inter.guild.roles, name=role_name)
                if role:
                    await member.add_roles(role)

            await inter.response.send_message(f"✅ تم منح الرتب للمستخدم {member.mention} بنجاح.", ephemeral=False)
            await review_channel.send(f"🎖️ تم قبول الطلب ومنح الرتب لـ {member.mention}")

        async def reject_callback(inter):
            if discord.utils.get(inter.user.roles, name=ADMIN_ROLE_NAME) is None:
                await inter.response.send_message("❌ هذا الزر مخصص للإدارة العليا فقط.", ephemeral=True)
                return
            await inter.response.send_message("🚫 تم رفض الطلب.", ephemeral=False)

        approve_button.callback = approve_callback
        reject_button.callback = reject_callback

        view = View()
        view.add_item(approve_button)
        view.add_item(reject_button)

        await review_channel.send(embed=embed, view=view)
        await interaction.response.send_message("✅ تم إرسال طلبك للمراجعة بنجاح!", ephemeral=True)


# ===== Views =====
class RequestView(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(CategorySelect())


class CategorySelect(Select):
    def __init__(self):
        options = [discord.SelectOption(label=k, value=k) for k in ROLE_STRUCTURE.keys()]
        super().__init__(placeholder="اختر نوع الرتبة:", options=options)

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.edit_message(view=DepartmentView(self.values[0]))


class DepartmentView(View):
    def __init__(self, category):
        super().__init__(timeout=None)
        self.add_item(DepartmentSelect(category))


class DepartmentSelect(Select):
    def __init__(self, category):
        self.category = category
        options = [discord.SelectOption(label=k, value=k) for k in ROLE_STRUCTURE[category].keys()]
        super().__init__(placeholder="اختر القسم:", options=options)

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.edit_message(view=SubcategoryView(self.category, self.values[0]))


class SubcategoryView(View):
    def __init__(self, category, department):
        super().__init__(timeout=None)
        self.add_item(SubcategorySelect(category, department))


class SubcategorySelect(Select):
    def __init__(self, category, department):
        self.category = category
        self.department = department
        options = [discord.SelectOption(label=k, value=k) for k in ROLE_STRUCTURE[category][department].keys()]
        super().__init__(placeholder="اختر الفرع:", options=options)

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.edit_message(
            view=RankView(self.category, self.department, self.values[0])
        )


class RankView(View):
    def __init__(self, category, department, subcategory):
        super().__init__(timeout=None)
        self.add_item(RankSelect(category, department, subcategory))


class RankSelect(Select):
    def __init__(self, category, department, subcategory):
        self.category = category
        self.department = department
        self.subcategory = subcategory
        ranks = ROLE_STRUCTURE[category][department][subcategory]
        options = [discord.SelectOption(label=r, value=r) for r in ranks]
        super().__init__(placeholder="اختر الرتبة:", options=options)

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_modal(IDModal(self.category, self.department, self.subcategory, self.values[0]))


# ===== Setup Command =====
@bot.tree.command(name="setup", description="إرسال رسالة طلب الرتب")
async def setup(interaction: discord.Interaction):
    if discord.utils.get(interaction.user.roles, name=ADMIN_ROLE_NAME) is None:
        await interaction.response.send_message("❌ هذا الأمر مخصص فقط للإدارة العليا.", ephemeral=True)
        return

    embed = discord.Embed(
        title="🎖️ طلب رتبة",
        description="📜 اضغط الزر بالأسفل لتقديم طلب رتبة جديدة.\n⚠️ فقط الرتب المصرح لها يمكنها الطلب.",
        color=0x3498db
    )
    embed.set_image(url=EMBED_IMAGE_URL)

    button = Button(label="🎟️ طلب رتبة", style=discord.ButtonStyle.success)

    async def button_callback(inter):
        # تحقق من صلاحية الرتبة
        if not any(role.name in ALLOWED_ROLES for role in inter.user.roles):
            await inter.response.send_message("❌ لا تملك صلاحية تقديم طلب رتبة.", ephemeral=True)
            return
        await inter.response.send_message("🎟️ اختر نوع الرتبة:", view=RequestView(), ephemeral=True)

    button.callback = button_callback

    view = View()
    view.add_item(button)

    await interaction.channel.send(embed=embed, view=view)
    await interaction.response.send_message("✅ تم إرسال رسالة الطلب بنجاح!", ephemeral=True)


@bot.event
async def on_ready():
    print(f"✅ تم تشغيل البوت باسم {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"تم تسجيل {len(synced)} أوامر.")
    except Exception as e:
        print(e)

bot.run("MTQzNjM3ODY4MTI1MjUxMTgxNQ.GLMfdS.FxupZZwiYQ7AHp84q4QKD1AXvXIKXKycfFvSkc")
