# -*- coding: utf-8 -*-
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# 注册中文字体
try:
    pdfmetrics.registerFont(TTFont('SimSun', 'C:/Windows/Fonts/simsun.ttc'))
except:
    try:
        pdfmetrics.registerFont(TTFont('SimSun', 'C:/Windows/Fonts/simsun.ttf'))
    except:
        pdfmetrics.registerFont(TTFont('SimSun', 'msyh.ttc'))

def create_dishes_pdf():
    """生成菜品文档PDF"""
    doc = SimpleDocTemplate("D:/Project/Catering_fastApi/doc/菜品文档.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    
    # 自定义样式
    title_style = ParagraphStyle(
        'ChineseTitle',
        parent=styles['Heading1'],
        fontName='SimSun',
        fontSize=24,
        alignment=TA_CENTER,
        spaceAfter=30
    )
    
    heading_style = ParagraphStyle(
        'ChineseHeading',
        parent=styles['Heading2'],
        fontName='SimSun',
        fontSize=16,
        spaceAfter=15,
        spaceBefore=10
    )
    
    normal_style = ParagraphStyle(
        'ChineseNormal',
        parent=styles['Normal'],
        fontName='SimSun',
        fontSize=11,
        leading=18,
        alignment=TA_LEFT
    )
    
    story = []
    
    # 标题
    story.append(Paragraph("美味佳肴 - 50道经典菜品菜谱", title_style))
    story.append(Spacer(1, 0.5*cm))
    
    # 50道菜品
    dishes = [
        {"name": "宫保鸡丁", "ingredients": "鸡胸肉300g、花生米50g、干辣椒10g、花椒5g、葱姜蒜适量", "steps": "1.鸡胸肉切丁腌制 2.热油爆香辣椒花椒 3.下鸡丁翻炒 4.加入花生米和调料 5.出锅装盘", "time": "15分钟", "difficulty": "简单"},
        {"name": "鱼香肉丝", "ingredients": "猪里脊300g、木耳50g、胡萝卜50g、青椒50g、鱼香调料", "steps": "1.肉切丝腌制 2.配菜切丝 3.调鱼香汁 4.热油炒肉丝 5.加入配菜和调料翻炒", "time": "20分钟", "difficulty": "中等"},
        {"name": "麻婆豆腐", "ingredients": "嫩豆腐400g、牛肉末100g、豆瓣酱30g、花椒粉5g", "steps": "1.豆腐切块焯水 2.炒香牛肉末 3.加入豆瓣酱炒出红油 4.放入豆腐炖煮 5.撒花椒粉出锅", "time": "15分钟", "difficulty": "简单"},
        {"name": "红烧肉", "ingredients": "五花肉500g、冰糖30g、生抽老抽适量、八角桂皮香叶", "steps": "1.五花肉切块焯水 2.炒糖色 3.放入肉块翻炒 4.加入调料和水炖煮 5.大火收汁", "time": "90分钟", "difficulty": "中等"},
        {"name": "糖醋排骨", "ingredients": "排骨500g、白糖50g、醋30g、番茄酱20g", "steps": "1.排骨焯水 2.煎至金黄 3.调糖醋汁 4.倒入排骨焖煮 5.收汁装盘", "time": "40分钟", "difficulty": "中等"},
        {"name": "回锅肉", "ingredients": "五花肉400g、青蒜100g、豆瓣酱30g、豆豉10g", "steps": "1.五花肉煮熟切片 2.煸炒出油 3.加入豆瓣酱豆豉 4.放入青蒜翻炒 5.出锅", "time": "25分钟", "difficulty": "简单"},
        {"name": "水煮鱼", "ingredients": "草鱼1条、豆芽200g、干辣椒50g、花椒20g", "steps": "1.鱼片腌制 2.豆芽焯水垫底 3.煮鱼片 4.铺上辣椒花椒 5.淋热油", "time": "30分钟", "difficulty": "较难"},
        {"name": "辣子鸡", "ingredients": "鸡腿肉500g、干辣椒100g、花椒20g、芝麻适量", "steps": "1.鸡肉切块腌制 2.炸至金黄 3.炒香辣椒花椒 4.放入鸡块翻炒 5.撒芝麻", "time": "35分钟", "difficulty": "中等"},
        {"name": "东坡肉", "ingredients": "五花肉600g、黄酒200ml、冰糖50g、葱姜", "steps": "1.五花肉焯水 2.砂锅铺葱姜 3.放入肉和调料 4.小火炖2小时 5.收汁", "time": "150分钟", "difficulty": "较难"},
        {"name": "北京烤鸭", "ingredients": "鸭子1只、甜面酱、黄瓜、葱丝、薄饼", "steps": "1.鸭子处理腌制 2.风干 3.烤制 4.片皮 5.配酱料食用", "time": "240分钟", "difficulty": "难"},
        {"name": "清蒸鲈鱼", "ingredients": "鲈鱼1条、姜葱适量、蒸鱼豉油30g", "steps": "1.鱼处理干净 2.铺姜葱 3.上锅蒸8分钟 4.倒掉蒸水 5.淋豉油和热油", "time": "15分钟", "difficulty": "简单"},
        {"name": "蒜蓉粉丝蒸扇贝", "ingredients": "扇贝6个、粉丝50g、蒜蓉50g、蒸鱼豉油", "steps": "1.粉丝泡软 2.扇贝处理干净 3.铺粉丝和蒜蓉 4.蒸5分钟 5.淋豉油", "time": "15分钟", "difficulty": "简单"},
        {"name": "椒盐虾", "ingredients": "鲜虾500g、椒盐10g、葱姜蒜、辣椒", "steps": "1.虾处理干净 2.炸至酥脆 3.炒香配料 4.放入虾和椒盐 5.翻炒均匀", "time": "20分钟", "difficulty": "简单"},
        {"name": "干煸四季豆", "ingredients": "四季豆400g、肉末100g、芽菜30g、干辣椒", "steps": "1.四季豆去筋 2.煸炒至皱皮 3.炒香肉末芽菜 4.放入四季豆 5.调味出锅", "time": "20分钟", "difficulty": "简单"},
        {"name": "地三鲜", "ingredients": "土豆2个、茄子2个、青椒2个、葱姜蒜", "steps": "1.食材切块 2.分别过油 3.炒香调料 4.放入食材翻炒 5.调味出锅", "time": "25分钟", "difficulty": "简单"},
        {"name": "西红柿炒鸡蛋", "ingredients": "西红柿3个、鸡蛋4个、白糖10g、葱花", "steps": "1.鸡蛋炒散 2.西红柿炒出汁 3.混合翻炒 4.加糖调味 5.撒葱花", "time": "10分钟", "difficulty": "简单"},
        {"name": "酸辣土豆丝", "ingredients": "土豆2个、干辣椒10g、醋20g、花椒5g", "steps": "1.土豆切丝泡水 2.炒香辣椒花椒 3.放入土豆丝 4.加醋调味 5.快速翻炒", "time": "10分钟", "difficulty": "简单"},
        {"name": "蚝油生菜", "ingredients": "生菜400g、蚝油30g、蒜蓉20g", "steps": "1.生菜洗净 2.焯水 3.摆盘 4.炒香蒜蓉加蚝油 5.淋在生菜上", "time": "5分钟", "difficulty": "简单"},
        {"name": "凉拌黄瓜", "ingredients": "黄瓜2根、蒜末20g、醋20g、辣椒油10g", "steps": "1.黄瓜拍碎切段 2.调凉拌汁 3.倒入黄瓜 4.拌匀 5.冷藏后更佳", "time": "5分钟", "difficulty": "简单"},
        {"name": "皮蛋豆腐", "ingredients": "嫩豆腐1盒、皮蛋2个、酱油20g、香油10g", "steps": "1.豆腐切块 2.皮蛋切丁 3.摆盘 4.淋调料 5.拌匀食用", "time": "5分钟", "difficulty": "简单"},
        {"name": "夫妻肺片", "ingredients": "牛肚牛肉各200g、红油50g、花生碎30g、香菜", "steps": "1.肉类煮熟切片 2.调红油汁 3.淋在肉片上 4.撒花生碎香菜 5.拌匀", "time": "60分钟", "difficulty": "中等"},
        {"name": "口水鸡", "ingredients": "鸡腿2个、红油40g、花椒油10g、芝麻酱20g", "steps": "1.鸡腿煮熟 2.切块摆盘 3.调酱汁 4.淋在鸡肉上 5.撒葱花芝麻", "time": "30分钟", "difficulty": "简单"},
        {"name": "白切鸡", "ingredients": "三黄鸡1只、姜葱适量、蘸料", "steps": "1.鸡处理干净 2.水中加入姜葱 3.浸熟鸡肉 4.切块 5.配蘸料食用", "time": "40分钟", "difficulty": "中等"},
        {"name": "盐焗鸡", "ingredients": "鸡1只、粗盐500g、沙姜粉10g", "steps": "1.鸡腌制 2.炒热粗盐 3.包裹鸡肉 4.焗制 5.拆封食用", "time": "90分钟", "difficulty": "中等"},
        {"name": "梅菜扣肉", "ingredients": "五花肉500g、梅菜100g、生抽老抽", "steps": "1.五花肉煮熟 2.抹老抽炸制 3.切片 4.铺梅菜 5.蒸1小时", "time": "120分钟", "difficulty": "较难"},
        {"name": "粉蒸肉", "ingredients": "五花肉400g、蒸肉粉100g、红薯200g", "steps": "1.肉切片腌制 2.裹蒸肉粉 3.红薯垫底 4.上锅蒸 5.出锅撒葱花", "time": "90分钟", "difficulty": "中等"},
        {"name": "小炒肉", "ingredients": "五花肉300g、青椒200g、豆豉10g、蒜片", "steps": "1.肉切片 2.煸炒出油 3.加入豆豉蒜片 4.放入青椒 5.快速翻炒", "time": "15分钟", "difficulty": "简单"},
        {"name": "农家小炒肉", "ingredients": "瘦肉300g、螺丝椒200g、蒜苗50g", "steps": "1.肉切片腌制 2.辣椒煸炒 3.炒肉片 4.混合翻炒 5.调味出锅", "time": "15分钟", "difficulty": "简单"},
        {"name": "剁椒鱼头", "ingredients": "鱼头1个、剁椒100g、姜葱蒜、蒸鱼豉油", "steps": "1.鱼头处理干净 2.铺剁椒 3.上锅蒸 4.淋热油 5.撒葱花", "time": "25分钟", "difficulty": "简单"},
        {"name": "清炒虾仁", "ingredients": "虾仁300g、黄瓜50g、胡萝卜50g、蛋清1个", "steps": "1.虾仁腌制 2.配菜切丁 3.滑炒虾仁 4.加入配菜 5.调味出锅", "time": "15分钟", "difficulty": "简单"},
        {"name": "龙井虾仁", "ingredients": "虾仁400g、龙井茶叶10g、蛋清1个", "steps": "1.虾仁腌制 2.茶叶泡开 3.滑炒虾仁 4.加入茶叶 5.快速翻炒", "time": "15分钟", "difficulty": "中等"},
        {"name": "松鼠桂鱼", "ingredients": "桂鱼1条、番茄酱50g、白糖30g、松子", "steps": "1.鱼改刀 2.挂糊炸制 3.调糖醋汁 4.淋在鱼上 5.撒松子", "time": "45分钟", "difficulty": "难"},
        {"name": "蟹粉狮子头", "ingredients": "猪肉500g、蟹粉100g、白菜200g", "steps": "1.肉剁碎 2.加入蟹粉 3.做成丸子 4.放入白菜炖煮 5.小火焖制", "time": "120分钟", "difficulty": "难"},
        {"name": "佛跳墙", "ingredients": "鲍鱼海参鱼翅各50g、鸡肉200g、高汤", "steps": "1.食材分别处理 2.层层码放 3.加入高汤 4.密封炖煮 5.慢火煨制", "time": "480分钟", "difficulty": "难"},
        {"name": "叫花鸡", "ingredients": "鸡1只、荷叶2张、泥土适量、调料", "steps": "1.鸡腌制 2.荷叶包裹 3.泥巴封裹 4.烤制 5.敲开食用", "time": "180分钟", "difficulty": "难"},
        {"name": "文昌鸡", "ingredients": "文昌鸡1只、姜葱、蘸料", "steps": "1.鸡处理干净 2.白切煮熟 3.切块 4.配姜葱蘸料 5.食用", "time": "40分钟", "difficulty": "中等"},
        {"name": "羊肉泡馍", "ingredients": "羊肉300g、馍2个、粉丝50g、香菜", "steps": "1.羊肉炖煮 2.馍掰小块 3.加入羊肉汤 4.放入粉丝 5.撒香菜", "time": "180分钟", "difficulty": "中等"},
        {"name": "肉夹馍", "ingredients": "五花肉300g、馍2个、青椒50g", "steps": "1.肉炖烂 2.剁碎 3.加入青椒 4.馍切开 5.夹入肉馅", "time": "120分钟", "difficulty": "中等"},
        {"name": "兰州拉面", "ingredients": "高筋面粉500g、牛肉300g、萝卜100g、香菜", "steps": "1.和面醒面 2.拉制面条 3.牛肉炖汤 4.煮面 5.加入汤和配料", "time": "180分钟", "difficulty": "难"},
        {"name": "担担面", "ingredients": "面条300g、肉末100g、芽菜30g、红油", "steps": "1.面条煮熟 2.炒肉末芽菜 3.调酱汁 4.拌匀 5.撒葱花", "time": "20分钟", "difficulty": "简单"},
        {"name": "热干面", "ingredients": "碱水面300g、芝麻酱50g、萝卜干30g、葱花", "steps": "1.面条煮熟 2.调芝麻酱 3.加入配料 4.拌匀 5.趁热食用", "time": "15分钟", "difficulty": "简单"},
        {"name": "炸酱面", "ingredients": "面条300g、五花肉200g、黄酱50g、黄瓜丝", "steps": "1.肉切丁 2.炒炸酱 3.面条煮熟 4.码上菜码 5.淋炸酱", "time": "30分钟", "difficulty": "简单"},
        {"name": "扬州炒饭", "ingredients": "米饭300g、虾仁50g、火腿50g、鸡蛋2个、青豆", "steps": "1.米饭打散 2.炒鸡蛋 3.加入配料 4.放入米饭 5.翻炒均匀", "time": "15分钟", "difficulty": "简单"},
        {"name": "煲仔饭", "ingredients": "大米300g、腊肠100g、鸡肉100g、青菜", "steps": "1.米浸泡 2.放入砂锅 3.加入配料 4.小火煲制 5.淋酱汁", "time": "45分钟", "difficulty": "中等"},
        {"name": "粽子", "ingredients": "糯米500g、五花肉200g、粽叶、咸蛋黄", "steps": "1.糯米浸泡 2.肉腌制 3.包粽子 4.煮制 5.食用", "time": "240分钟", "difficulty": "中等"},
        {"name": "汤圆", "ingredients": "糯米粉300g、黑芝麻馅100g、白糖", "steps": "1.和面 2.包馅 3.搓圆 4.煮熟 5.加糖食用", "time": "60分钟", "difficulty": "中等"},
        {"name": "春卷", "ingredients": "春卷皮10张、肉丝100g、蔬菜丝200g", "steps": "1.炒馅料 2.包春卷 3.封口 4.炸制 5.沥油食用", "time": "30分钟", "difficulty": "中等"},
        {"name": "饺子", "ingredients": "面粉300g、猪肉馅200g、白菜200g、韭菜50g", "steps": "1.和面 2.调馅 3.包饺子 4.煮熟 5.配蘸料", "time": "60分钟", "difficulty": "中等"},
        {"name": "包子", "ingredients": "面粉400g、酵母5g、肉馅200g、葱花", "steps": "1.发面 2.调馅 3.包包子 4.醒发 5.蒸制", "time": "120分钟", "difficulty": "中等"},
        {"name": "月饼", "ingredients": "月饼皮300g、莲蓉馅200g、咸蛋黄10个", "steps": "1.做饼皮 2.包馅 3.压模 4.刷蛋液 5.烤制", "time": "90分钟", "difficulty": "较难"},
    ]
    
    for i, dish in enumerate(dishes, 1):
        story.append(Paragraph(f"{i}. {dish['name']}", heading_style))
        story.append(Paragraph(f"<b>食材:</b> {dish['ingredients']}", normal_style))
        story.append(Paragraph(f"<b>烹饪时间:</b> {dish['time']}  |  <b>难度:</b> {dish['difficulty']}", normal_style))
        story.append(Paragraph(f"<b>制作步骤:</b> {dish['steps']}", normal_style))
        story.append(Spacer(1, 0.3*cm))
        
        # 每10道菜后分页
        if i % 10 == 0 and i < 50:
            story.append(PageBreak())
    
    doc.build(story)
    print("[OK] 菜品文档.pdf 生成成功")

def create_business_pdf():
    """生成商家信息文档PDF"""
    doc = SimpleDocTemplate("D:/Project/Catering_fastApi/doc/商家信息文档.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'ChineseTitle',
        parent=styles['Heading1'],
        fontName='SimSun',
        fontSize=24,
        alignment=TA_CENTER,
        spaceAfter=30
    )
    
    heading_style = ParagraphStyle(
        'ChineseHeading',
        parent=styles['Heading2'],
        fontName='SimSun',
        fontSize=16,
        spaceAfter=15,
        spaceBefore=10
    )
    
    normal_style = ParagraphStyle(
        'ChineseNormal',
        parent=styles['Normal'],
        fontName='SimSun',
        fontSize=12,
        leading=20,
        alignment=TA_LEFT
    )
    
    story = []
    
    # 标题
    story.append(Paragraph("美味轩餐饮有限公司 - 商家信息", title_style))
    story.append(Spacer(1, 0.5*cm))
    
    # 商家介绍
    content = """
    <b>关于我们</b><br/><br/>
    美味轩餐饮有限公司成立于2015年，是一家专注于传统中式美食的连锁餐饮企业。我们秉承"传承经典，创新美味"的经营理念，致力于为顾客提供最正宗、最美味的中式佳肴。经过多年发展，我们已在多个城市开设分店，赢得了广大食客的信赖与喜爱。<br/><br/>
    
    <b>我们的特色</b><br/><br/>
    美味轩拥有专业的厨师团队，所有菜品均由经验丰富的主厨亲自把关。我们坚持选用新鲜优质的食材，每日采购，确保每一道菜品的新鲜度和口感。我们的菜单涵盖川菜、粤菜、湘菜、浙菜等八大菜系，共有50余道经典菜品，能够满足不同顾客的口味需求。<br/><br/>
    
    <b>门店信息</b><br/><br/>
    <b>总部地址：</b>北京市朝阳区美食大街88号<br/>
    <b>联系电话：</b>400-888-6666<br/>
    <b>营业时间：</b>周一至周日 10:00-22:00<br/>
    <b>官方网站：</b>www.meiweixuan.com<br/>
    <b>微信公众号：</b>美味轩餐饮<br/><br/>
    
    <b>分店地址</b><br/><br/>
    • 上海分店：上海市浦东新区世纪大道100号<br/>
    • 广州分店：广州市天河区体育西路50号<br/>
    • 深圳分店：深圳市福田区中心城福华路66号<br/>
    • 成都分店：成都市锦江区春熙路88号<br/>
    • 杭州分店：杭州市西湖区湖滨路33号<br/><br/>
    
    <b>服务理念</b><br/><br/>
    我们始终坚持"顾客至上，服务第一"的服务理念，为每一位顾客提供温馨舒适的用餐环境和周到细致的服务。无论是家庭聚餐、朋友聚会还是商务宴请，美味轩都是您的理想选择。我们提供包间预订、外卖配送、 catering服务等多元化服务，满足不同场景的用餐需求。<br/><br/>
    
    <b>荣誉资质</b><br/><br/>
    美味轩先后获得"中国餐饮百强企业"、"消费者信赖品牌"、"绿色餐饮示范单位"等多项荣誉称号。我们的多道招牌菜品在各类美食评选中屡获大奖，其中宫保鸡丁、红烧肉、水煮鱼等菜品深受顾客喜爱，成为必点招牌。<br/><br/>
    
    <b>联系我们</b><br/><br/>
    如有任何疑问或建议，欢迎随时与我们联系。您可以通过电话、微信、官网在线留言等方式与我们沟通。我们期待为您提供最优质的餐饮服务，让每一位顾客都能享受到美味与温馨的双重体验。<br/><br/>
    
    <i>美味轩餐饮有限公司 —— 用心做好每一道菜</i>
    """
    
    story.append(Paragraph(content, normal_style))
    
    doc.build(story)
    print("[OK] 商家信息文档.pdf 生成成功")

if __name__ == "__main__":
    create_dishes_pdf()
    create_business_pdf()
    print("\n所有PDF文档已生成完毕！")
