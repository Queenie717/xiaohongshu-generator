import streamlit as st
from openai import OpenAI

# GPT客户端

client = OpenAI(
    api_key="sk-WhJJ7WFYj8wJs8u8lglPdhqFfxaAhZJ6QOj12N2DFxGGrI8p",
    base_url="https://ai.jiuqingyunapi.top/v1"
)

# 页面标题

st.title("🚀 AI 小红书文案生成器")

st.write("输入产品信息，一键生成20条小红书种草文案")

# 用户输入

product_name = st.text_input("产品名称")

product_desc = st.text_area("产品介绍")

# 按钮

if st.button("开始生成"):

    if not product_name or not product_desc:
        st.warning("请填写完整信息")
    else:

        with st.spinner("AI正在疯狂写文案中..."):

            prompt = f"""
你是一名小红书爆款文案专家。

产品名称：
{product_name}

产品介绍：
{product_desc}

请生成20条小红书种草文案。

要求：

1. 像真实用户分享
2. 不要广告味
3. 每条300字以内
4. 编号输出
5. 口语化
"""

            try:

                response = client.chat.completions.create(
                    model="gpt-5.4",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                result = response.choices[0].message.content

                st.success("生成成功！")

                st.text_area(
                    "生成结果",
                    result,
                    height=600
                )

            except Exception as e:

                st.error("发生错误")

                st.code(str(e))
