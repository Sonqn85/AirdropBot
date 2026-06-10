import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8632238903:AAFtIIIEDZogbPwMNyafQGzlXCOSeiYRLr4"
alerts = {}
with open("Projects.txt", "r", encoding="utf-8") as f:
    projects = [line.strip() for line in f if line.strip()]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Xin chào! Bot Airdrop đang hoạt động 🚀"
    )

async def btc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

        data = requests.get(url).json()

        price = data["bitcoin"]["usd"]

        await update.message.reply_text(
            f"💰 BTC hiện tại: {price:,} USD"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi lấy giá BTC: {e}"
        )
async def eth(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd"

        data = requests.get(url).json()

        price = data["ethereum"]["usd"]

        await update.message.reply_text(
            f"💎 ETH hiện tại: {price:,} USD"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi lấy giá ETH: {e}"
        )
async def sol(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd"

        data = requests.get(url).json()

        price = data["solana"]["usd"]

        await update.message.reply_text(
            f"☀️ SOL hiện tại: {price:,} USD"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi lấy giá SOL: {e}"
        )
async def bnb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=binancecoin&vs_currencies=usd"

        data = requests.get(url).json()

        price = data["binancecoin"]["usd"]

        await update.message.reply_text(
            f"🟡 BNB hiện tại: {price:,} USD"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi lấy giá BNB: {e}"
        )
async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana,binancecoin&vs_currencies=usd"

        data = requests.get(url).json()

        btc_price = data["bitcoin"]["usd"]
        eth_price = data["ethereum"]["usd"]
        sol_price = data["solana"]["usd"]
        bnb_price = data["binancecoin"]["usd"]

        message = (
            f"💰 BTC: {btc_price:,} USD\n"
            f"💎 ETH: {eth_price:,} USD\n"
            f"☀️ SOL: {sol_price:,} USD\n"
            f"🟡 BNB: {bnb_price:,} USD"
        )

        await update.message.reply_text(message)

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi lấy giá coin: {e}"
        )
async def fear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.alternative.me/fng/"

        data = requests.get(url).json()

        value = data["data"][0]["value"]
        classification = data["data"][0]["value_classification"]

        await update.message.reply_text(
            f"😨 Fear & Greed Index: {value}\n\n"
            f"Trạng thái: {classification}"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi lấy Fear & Greed Index: {e}"
        )
async def market(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.coingecko.com/api/v3/global"

        data = requests.get(url).json()

        market_cap = data["data"]["total_market_cap"]["usd"]
        volume = data["data"]["total_volume"]["usd"]
        btc_dominance = data["data"]["market_cap_percentage"]["btc"]

        await update.message.reply_text(
            f"🌍 Tổng vốn hóa: {market_cap:,.0f} USD\n\n"
            f"📊 Khối lượng 24h: {volume:,.0f} USD\n\n"
            f"₿ BTC Dominance: {btc_dominance:.2f}%"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi lấy dữ liệu thị trường: {e}"
        )
async def airdrop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🎁 Nguồn theo dõi airdrop:\n\n"
        "• Airdrops.io\n"
        "• CoinMarketCap Airdrops\n"
        "• Galxe\n"
        "• Zealy\n"
        "• Layer3\n\n"
        "💡 Kiểm tra các chiến dịch mới mỗi ngày."
    )

    await update.message.reply_text(message)
async def unlock(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🔓 Token Unlock Sắp Tới\n\n"
        "• SUI - Theo lịch dự án\n"
        "• ARB - Theo lịch dự án\n"
        "• APT - Theo lịch dự án\n"
        "• STRK - Theo lịch dự án\n"
        "• ZK - Theo lịch dự án\n"
        "• EIGEN - Theo lịch dự án\n\n"
        "📊 Theo dõi thêm trên Tokenomist."
    )

    await update.message.reply_text(message)
async def portfolio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        # Giá coin
        price_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana,binancecoin&vs_currencies=usd"
        price_data = requests.get(price_url).json()

        btc = price_data["bitcoin"]["usd"]
        eth = price_data["ethereum"]["usd"]
        sol = price_data["solana"]["usd"]
        bnb = price_data["binancecoin"]["usd"]

        # Fear & Greed
        fear_url = "https://api.alternative.me/fng/"
        fear_data = requests.get(fear_url).json()

        fear_value = fear_data["data"][0]["value"]
        fear_class = fear_data["data"][0]["value_classification"]

        message = (
            "💼 Portfolio Dashboard\n\n"
            f"💰 BTC: {btc:,} USD\n"
            f"💎 ETH: {eth:,} USD\n"
            f"☀️ SOL: {sol:,} USD\n"
            f"🟡 BNB: {bnb:,} USD\n\n"
            f"😨 Fear & Greed: {fear_value} ({fear_class})"
        )

        await update.message.reply_text(message)

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi lấy dữ liệu portfolio: {e}"
        )
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🤖 DANH SÁCH LỆNH BOT\n\n"
        "/start - Khởi động bot\n"
        "/btc - Giá Bitcoin\n"
        "/eth - Giá Ethereum\n"
        "/sol - Giá Solana\n"
        "/bnb - Giá BNB\n"
        "/price - Xem nhiều coin cùng lúc\n"
        "/fear - Fear & Greed Index\n"
        "/market - Tổng quan thị trường\n"
        "/airdrop - Nguồn theo dõi airdrop\n"
        "/unlock - Token unlock đáng chú ý\n"
        "/portfolio - Dashboard crypto\n"
        "/watchlist - Danh sách dự án airdrop\n"
        "/addproject - Thêm dự án mới\n"
        "/removeproject - Xóa dự án khỏi watchlist\n"
        "/today - Dashboard airdrop hằng ngày\n"
        "/alert - Tạo cảnh báo giá\n"
        "/myalert - Xem cảnh báo\n"
        "/delalert - Xóa cảnh báo\n"
        "/help - Hiển thị danh sách lệnh"
    )

    await update.message.reply_text(message)
async def alert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        if len(context.args) != 2:
            await update.message.reply_text(
                "Cách dùng:\n/alert btc 120000"
            )
            return

        coin = context.args[0].lower()
        target_price = float(context.args[1])

        user_id = update.effective_user.id

        alerts[user_id] = {
            "coin": coin,
            "price": target_price
        }

        await update.message.reply_text(
            f"🔔 Đã lưu cảnh báo:\n{coin.upper()} = {target_price:,.0f} USD"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi: {e}"
        )
async def myalert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in alerts:
        await update.message.reply_text(
            "📭 Bạn chưa có cảnh báo nào."
        )
        return

    coin = alerts[user_id]["coin"]
    price = alerts[user_id]["price"]

    await update.message.reply_text(
        f"📌 Cảnh báo hiện tại:\n\n"
        f"{coin.upper()} = {price:,.0f} USD"
    )
async def delalert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in alerts:
        await update.message.reply_text(
            "📭 Bạn không có cảnh báo nào để xóa."
        )
        return

    del alerts[user_id]

    await update.message.reply_text(
        "🗑️ Đã xóa cảnh báo thành công."
    )
async def watchlist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = "⭐ WATCHLIST AIRDROP\n\n"

    for project in projects:
        message += f"• {project}\n"

    message += "\n📌 Theo dõi task, testnet và snapshot."

    await update.message.reply_text(message)
async def addproject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        if len(context.args) == 0:
            await update.message.reply_text(
                "Cách dùng:\n/addproject ten_du_an"
            )
            return

        project = " ".join(context.args)

        projects.append(project)

        with open("Projects.txt", "a", encoding="utf-8") as f:
             f.write(project + "\n")

        await update.message.reply_text(
            f"✅ Đã thêm dự án:\n{project}"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi: {e}"
        )
async def removeproject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        if len(context.args) == 0:
            await update.message.reply_text(
                "Cách dùng:\n/removeproject ten_du_an"
            )
            return

        project = " ".join(context.args)

        if project not in projects:
            await update.message.reply_text(
                f"❌ Không tìm thấy dự án:\n{project}"
            )
            return

        projects.remove(project)

        with open("Projects.txt", "w", encoding="utf-8") as f:
            for p in projects:
                f.write(p + "\n")

        await update.message.reply_text(
            f"🗑️ Đã xóa dự án:\n{project}"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi: {e}"
        )
async def today(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
        data = requests.get(url).json()

        btc = data["bitcoin"]["usd"]
        eth = data["ethereum"]["usd"]

        fear_url = "https://api.alternative.me/fng/"
        fear_data = requests.get(fear_url).json()

        fear_value = fear_data["data"][0]["value"]
        fear_class = fear_data["data"][0]["value_classification"]

        total_projects = len(projects)

        top_projects = "\n".join(
            [f"• {p}" for p in projects[:5]]
        )

        message = (
            "📅 AIRDROP DAILY DASHBOARD\n\n"
            f"⭐ Watchlist: {total_projects} dự án\n\n"
            "🔥 Dự án ưu tiên:\n"
            f"{top_projects}\n\n"
            f"💰 BTC: {btc:,} USD\n"
            f"💎 ETH: {eth:,} USD\n\n"
            f"😨 Fear & Greed: {fear_value} ({fear_class})\n\n"
            "📌 Đừng quên hoàn thành task hằng ngày!"
        )

        await update.message.reply_text(message)

    except Exception as e:
        await update.message.reply_text(
            f"Lỗi: {e}"
        )
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("btc", btc))
app.add_handler(CommandHandler("eth", eth))
app.add_handler(CommandHandler("sol", sol))
app.add_handler(CommandHandler("bnb", bnb))
app.add_handler(CommandHandler("price", price))
app.add_handler(CommandHandler("fear", fear))
app.add_handler(CommandHandler("market", market))
app.add_handler(CommandHandler("airdrop", airdrop))
app.add_handler(CommandHandler("unlock", unlock))
app.add_handler(CommandHandler("portfolio", portfolio))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("alert", alert))
app.add_handler(CommandHandler("myalert", myalert))
app.add_handler(CommandHandler("delalert", delalert))
app.add_handler(CommandHandler("watchlist", watchlist))
app.add_handler(CommandHandler("addproject", addproject))
app.add_handler(CommandHandler("removeproject", removeproject))
app.add_handler(CommandHandler("today", today))

print("Bot đang chạy...")

app.run_polling()


















