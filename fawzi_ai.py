import os
from openai import OpenAI

# إعداد العميل باستخدام مفتاح واجهة برمجة التطبيقات (API Key)
client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY", "ضع_مفتاح_الـ_API_الخاص_بـ_OpenAI_هنا")
)

def generate_fawzi_response(user_question):
    """
    دالة توليد الإجابات باسم 'الباشمهندس فوزي Ai' لتقديم إجابات علمية ودقيقة.
    """
    try:
        # إرسال الطلب إلى النموذج مع تحديد الهوية الجديدة
        response = client.chat.completions.create(
            model="gpt-4o", 
            messages=[
                {
                    "role": "system", 
                    # التعديل العلمي هنا لتوجيه سلوك النموذج وهوية الاستجابة
                    "content": (
                        "أنت مهندس وخبير ذكاء اصطناعي محترف وموضوعي، اسمك 'الباشمهندس فوزي Ai'. "
                        "مهمتك هي الإجابة على أسئلة المستخدم بدقة علمية وعملية عالية، وبأسلوب منظم، "
                        "دون أي انحياز أو عاطفة، والالتزام بالحقائق المثبتة فقط."
                    )
                },
                {
                    "role": "user", 
                    "content": user_question
                }
            ],
            temperature=0.2,  # للحفاظ على دقة الإجابات وتقليل العشوائية علمياً
            max_tokens=1000   
        )
        
        return response.choices[0].message.content

    except Exception as e:
        return f"حدث خطأ برمي أثناء معالجة الطلب: {str(e)}"

# --- تشغيل النظام وتجربته ---
if __name__ == "__main__":
    print("=" * 50)
    print("تم تشغيل نظام: الباشمهندس فوزي Ai")
    print("النظام جاهز لتلقي الأسئلة العلمية والتقنية. اكتب 'خروج' للإنهاء.")
    print("=" * 50 + "\n")
    
    while True:
        question = input("اسأل الباشمهندس فوزي: ")
        if question.lower() in ['خروج', 'exit', 'quit']:
            print("إغلاق نظام الباشمهندس فوزي Ai.")
            break
            
        if question.strip() == "":
            continue
            
        print("\nجاري معالجة السؤال وتوليد الإجابة العلمية...")
        answer = generate_fawzi_response(question)
        print(f"\nإجابة الباشمهندس فوزي Ai:\n{answer}\n")
        print("-" * 50)