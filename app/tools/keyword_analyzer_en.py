# app/tools/keyword_analyzer_en.py

def analyze_startup_keywords(idea):
    """
    Analyzes keywords from a startup idea
    and gives simple insights in English.
    """
    
    # Keyword dictionary with tips in English
    keyword_tips = {
        # Technology
        "app": "📱 Building an app. Focus on user experience!",
        "software": "💻 Software product. Consider SaaS model.",
        "ai": "🤖 Uses AI. Think about data to train the model.",
        "artificial intelligence": "🤖 Uses AI. Think about data to train the model.",
        "machine learning": "🧠 Advanced ML. Needs lots of data!",
        "blockchain": "🔗 Blockchain. Growing market but complex.",
        
        # Business
        "marketplace": "🏪 Marketplace. Needs supply AND demand.",
        "platform": "🖥️ Platform. Network effect is crucial.",
        "subscription": "📅 Subscription. Focus on customer retention.",
        "saas": "☁️ SaaS model. Recurring revenue is key.",
        
        # Industries
        "health": "🏥 Health. Regulations are important!",
        "healthcare": "🏥 Healthcare. Compliance is critical.",
        "education": "📚 Education. Quality content is key.",
        "edtech": "📚 EdTech. User engagement matters.",
        "finance": "💰 Finance. Security and trust are essential.",
        "fintech": "💰 FinTech. Regulatory compliance first.",
        "food": "🍔 Food. Logistics and quality matter.",
        "restaurant": "🍽️ Restaurant business. Location matters!",
        
        # Business Models
        "free": "🎁 Freemium model. How will you monetize?",
        "premium": "💎 Premium version. Show additional value.",
        "b2b": "🏢 B2B. Consultative sales and relationships.",
        "b2c": "👤 B2C. Marketing and brand awareness key.",
        
        # Audience
        "youth": "🧑 Youth audience. Modern design matters.",
        "teen": "🧑 Teen audience. Social features important.",
        "elderly": "👵 Elderly audience. Simple interface is crucial.",
        "senior": "👵 Senior audience. Accessibility matters.",
        "business": "🏢 Business customers. ROI is everything.",
        
        # Trends
        "sustainable": "🌱 Sustainable. Eco-conscious market growing.",
        "green": "🌿 Green tech. Environmental impact matters.",
        "remote": "🏠 Remote work. Digital nomad trend.",
        "delivery": "🚚 Delivery. Logistics and speed matter.",
        "online": "🌐 Online. Digital transformation opportunity.",
        
        # Monetization
        "ads": "📺 Advertising. Need large user base.",
        "advertising": "📺 Advertising. User attention is product.",
        "ecommerce": "🛒 E-commerce. Shopping cart optimization.",
        "shop": "🛍️ Online shop. Product photos matter!",
    }
    
    # Convert to lowercase for matching
    idea_lower = idea.lower()
    
    print("\n" + "="*60)
    print("🔍 STARTUP IDEA KEYWORD ANALYSIS")
    print("="*60)
    print(f"📌 Idea: {idea}")
    print("-"*60)
    
    # Find keywords
    keywords_found = []
    tips_found = []
    
    for keyword, tip in keyword_tips.items():
        if keyword in idea_lower:
            keywords_found.append(keyword)
            tips_found.append(tip)
    
    # Show results
    if keywords_found:
        print("✅ Keywords identified:")
        for i in range(len(keywords_found)):
            print(f"   {i+1}. '{keywords_found[i]}' → {tips_found[i]}")
    else:
        print("⚠️ No specific keywords found.")
        print("   Suggestion: Be more specific in your description!")
    
    # Simple metrics
    print("\n📊 SIMPLE METRICS:")
    print(f"   • Description length: {len(idea)} characters")
    print(f"   • Word count: {len(idea.split())}")
    
    # Extra tip
    if len(idea.split()) < 5:
        print("\n💡 TIP: Describe your idea in more detail (minimum 5-10 words)")
    elif len(idea.split()) > 20:
        print("\n💡 TIP: Try to summarize your idea in fewer words (be objective)")
    else:
        print("\n💡 TIP: Good description length! 👍")
    
    print("="*60)
    
    return {
        "idea": idea,
        "keywords_found": keywords_found,
        "tips": tips_found,
        "word_count": len(idea.split()),
        "char_count": len(idea)
    }

if __name__ == "__main__":
    print("🚀 STARTUP IDEA KEYWORD ANALYZER")
    print("Type 'test' to see examples or 'exit' to quit")
    
    # Example ideas for testing
    examples = [
        "A mobile app for food delivery",
        "AI-powered platform for online education",
        "Blockchain solution for supply chain",
        "Sustainable marketplace for organic products",
        "SaaS for small business management",
        "Healthcare platform for elderly people"
    ]
    
    while True:
        print("\n" + "-"*40)
        idea = input("📝 Enter your idea: ")
        
        if idea.lower() == 'exit':
            print("👋 Goodbye!")
            break
        elif idea.lower() == 'test':
            print("\n🔬 TESTING WITH EXAMPLES:")
            for i, ex in enumerate(examples, 1):
                print(f"\n--- Example {i} ---")
                analyze_startup_keywords(ex)
        elif idea.strip() == "":
            print("❌ Please enter something!")
        else:
            analyze_startup_keywords(idea)