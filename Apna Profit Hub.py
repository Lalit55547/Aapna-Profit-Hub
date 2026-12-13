import streamlit as st

# पेज सेटिंग
st.set_page_config(page_title="Apna Profit Hub", page_icon="🚀", layout="wide")

# 1. भाषा चुनने का बटन
lang = st.radio("Select Language / भाषा चुनें / भाषा निवडा:", ("हिंदी", "मराठी", "English"), horizontal=True)

# 2. भाषा के अनुसार टेक्स्ट सेटिंग
if lang == "हिंदी":
    title_txt = "🚀 अपना प्रॉफिट हब (Apna Profit Hub)"
    sub_txt = "बचत भी, मुनाफ़ा भी! — आपके शहर के सबसे बेहतरीन ऑफर्स और स्कीम्स"
    tab1_txt, tab2_txt = "🎁 आज के बेस्ट ऑफर्स (Deals)", "📢 विज्ञापन दें (Advertise With Us)"
    cat_lbl = "कैटेगरी चुनें:"
    cats = ["सभी (All)", "☀️ सोलर और इलेक्ट्रॉनिक्स", "🛒 लोकल दुकानें / राशन", "🏠 प्रॉपर्टी / रियल एस्टेट"]
elif lang == "मराठी":
    title_txt = "🚀 अपना प्रॉफिट हब (Apna Profit Hub)"
    sub_txt = "बचत आणि नफा दोन्ही! — तुमच्या शहरातील सर्वोत्तम ऑफर्स आणि योजना"
    tab1_txt, tab2_txt = "🎁 आजच्या बेस्ट ऑफर्स (Deals)", "📢 जाहिरात द्या (Advertise With Us)"
    cat_lbl = "कॅटेगरी निवडा:"
    cats = ["सर्व (All)", "☀️ सोलर आणि इलेक्ट्रॉनिक्स", "🛒 लोकल दुकाने / किराणा", "🏠 प्रॉपर्टी / रिअल इस्टेट"]
else:
    title_txt = "🚀 Apna Profit Hub"
    sub_txt = "Smart Savings & Direct Profit! — Best Local Deals, Schemes & Offers"
    tab1_txt, tab2_txt = "🎁 Today's Best Deals", "📢 Advertise With Us"
    cat_lbl = "Select Category:"
    cats = ["All", "☀️ Solar & Electronics", "🛒 Local Shops / Grocery", "🏠 Property / Real Estate"]

st.markdown(f"<h1 style='font-size: 28px; margin-bottom: 0px;'>{title_txt}</h1>", unsafe_allow_html=True)
st.caption(sub_txt)

# 3. दो मुख्य टैब
tab1, tab2 = st.tabs([tab1_txt, tab2_txt])

# ==================== टैब 1: आम ग्राहकों के लिए ऑफर्स ====================
with tab1:
    selected_cat = st.selectbox(cat_lbl, cats)
    st.markdown("---")

    ads_list = [
        {
            "category": cats[1],
            "badge": "🔥 FEATURED PARTNER | सरकारी सब्सिडी",
            "title": "☀️ PM सूर्य घर सोलर योजना — 3kW सिस्टम पर ₹78,000 तक सब्सिडी",
            "company": "Daivik Udyam (Maharashtra)",
            "offer": "अपना बिजली बिल ₹0 करें! फ्री साइट विज़िट + 2 साल की फ्री मेंटेनेंस और आसान बैंक लोन सुविधा।",
            "coupon": "D555",
            "phone": "919960055547"
        },
        {
            "category": cats[1],
            "badge": "⚡ MEGA SALE",
            "title": "🌀 5-Star BLDC पंखे और Inverter AC पर फ्लैट 25% की छूट",
            "company": "Daivik Udyam — Energy Saving Store",
            "offer": "पुराना पंखा दें और नया बिजली बचाने वाला BLDC पंखा पाएं ₹2,499 से शुरू।",
            "coupon": "D555",
            "phone": "919960055547"
        },
        {
            "category": cats[2],
            "badge": "🛒 DEMO LISTING (Sample)",
            "title": "🌾 महीने के राशन (Grocery) पर 15% तक की सीधी बचत + फ्री होम डिलीवरी",
            "company": "Your Local Super Mart (Ad Slot Available)",
            "offer": "₹2,000 की खरीदारी पर 1 लीटर कुकिंग ऑयल या 2kg चीनी बिल्कुल फ्री!",
            "coupon": "D555",
            "phone": "919960055547"
        },
        {
            "category": cats[3],
            "badge": "🏠 DEMO LISTING (Sample)",
            "title": "🏢 1 BHK & 2 BHK फ्लैट्स और NA प्लॉट्स — ज़ीरो ब्रोकरेज ऑफर",
            "company": "Your Real Estate Brand (Ad Slot Available)",
            "offer": "इस महीने बुकिंग करने पर रजिस्ट्रेशन चार्ज 50% माफ़ + आसान बैंक लोन।",
            "coupon": "D555",
            "phone": "919960055547"
        }
    ]

    for ad in ads_list:
        if selected_cat == cats[0] or selected_cat == ad["category"]:
            with st.container(border=True):
                st.caption(ad["badge"])
                st.subheader(ad["title"])
                st.write(f"**🏢 कंपनी / दुकान:** {ad['company']}")
                st.write(f"**🎁 ऑफर विवरण:** {ad['offer']}")
                
                c1, c2 = st.columns([1, 2])
                with c1:
                    st.success(f"🎟️ कूपन कोड: **{ad['coupon']}**")
                with c2:
                    wa_url = f"https://wa.me/919960055547?text=Hello,%20I%20saw%20your%20offer%20on%20Apna%20Profit%20Hub%20(Coupon:%20{ad['coupon']})."
                    st.link_button("📲 ऑफर का लाभ लें (WhatsApp करें)", wa_url)

# ==================== टैब 2: कंपनियों के लिए (कमाई का मॉडल) ====================
with tab2:
    st.header("📢 अपने बिज़नेस का विज्ञापन दें और नए ग्राहक पाएं!")
    st.write("**Apna Profit Hub** के माध्यम से अपने शहर और महाराष्ट्र के हजारों ग्राहकों तक सीधे पहुँचें।")
    
    st.markdown("---")
    st.subheader("💼 हमारे विज्ञापन पैकेज (Advertisement Plans)")
    
    p1, p2, p3 = st.columns(3)
    with p1:
        with st.container(border=True):
            st.subheader("🥉 Basic Listing")
            st.metric("शुल्क (Fee)", "₹ 999 / महीना")
            st.write("✅ कैटेगरी में बिज़नेस लिस्टिंग\n\n✅ कूपन कोड सुविधा\n\n✅ डायरेक्ट WhatsApp बटन")
    with p2:
        with st.container(border=True):
            st.subheader("🥇 Featured Top Ad")
            st.metric("शुल्क (Fee)", "₹ 2,499 / महीना")
            st.write("✅ होमपेज पर सबसे ऊपर दिखेगा\n\n✅ 'SPONSORED' बैज\n\n✅ 3x ज़्यादा ग्राहक लीड्स")
    with p3:
        with st.container(border=True):
            st.subheader("💎 Pay-Per-Lead")
            st.metric("शुल्क (Fee)", "₹ 15 / ग्राहक")
            st.write("✅ केवल पक्के ग्राहक मिलने पर पैसे दें\n\n✅ सोलर और प्रॉपर्टी के लिए बेस्ट\n\n✅ पूरी पारदर्शिता")

    st.markdown("---")
    st.subheader("🤝 विज्ञापन देने के लिए संपर्क करें")
    st.info("**Founder:** Lalit Mahajan | **Venture:** Daivik Udyam & Apna Profit Hub")
    admin_wa = "https://wa.me/919960055547"  # Replace with actual WhatsApp number
    st.link_button("📲 अभी विज्ञापन बुक करें (Chat on WhatsApp)", admin_wa)

# 4. प्रोफेशनल डेवलपर फुटर
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #FFFFFF; padding: 20px; background-color: #1E293B; border-radius: 12px; border: 1px solid #334155;'>
        <p style='margin: 0; font-size: 18px;'>Founded & Developed with 🚀 by <b style='color: #FFD700; font-size: 20px;'>Lalit Mahajan</b></p>
        <p style='margin: 6px 0 0 0; font-size: 14px; color: #CBD5E1;'>Daivik Udyam | Apna Profit Hub — Made for Smart Indian Households 🇮🇳</p>
    </div>
    """,
    unsafe_allow_html=True
)
