"""Render the homepage pricing sections. Run from any directory with Python 3."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]

PHONE = [
 ('AI phone ordering', 'AI 电话接单'),
 ('24/7 phone answering with a humanlike AI voice', '24/7 全天候接听，自然真人感 AI 语音'),
 ('Phone pickup orders', '电话自取订单'),
 ('Support for 7 languages', '支持 7 种语言'),
 ('Real-time menu updates', '实时菜单更新'),
 ('Restaurant FAQs', '餐厅常见问题解答'),
 ('Automated call transfer', '自动转接电话'),
 ('Phone order confirmation and status', '电话订单确认与状态查询'),
 ('Monthly sales reporting and analysis', '每月销售报表与分析'),
]
DIGITAL = [
 ('Branded, themed restaurant website with direct POS integration', '品牌主题餐厅网站，直接对接 POS'),
 ('AI-automated website SEO', 'AI 自动化网站 SEO'),
 ('Real-time website menu updates synchronized with your POS', '网站菜单与 POS 实时同步'),
 ('Conversational ordering through ChatGPT and Claude', '通过 ChatGPT 和 Claude 对话点餐'),
 ('Real-time AI-platform menu updates synchronized with your POS', 'AI 平台菜单与 POS 实时同步'),
 ('Online cart, supported checkout and order confirmations', '在线购物车、支持的结账方式与订单确认'),
 ('Delivery fleet integration with quotes from available providers', '对接配送服务商，获取可用报价'),
]
ADVANCED_PHONE = [
 ('Full AI Phone Ordering Assistant service', '完整 AI 电话接单助手服务'),
 ('Customer profiles and saved preferences', '顾客档案与偏好记录'),
 ('Fast repeat ordering from previous orders', '基于历史订单快速复购'),
 ('Menu-based upselling', '基于菜单的加购推荐'),
 ('Personalized upselling based on customer preferences', '基于顾客偏好的个性化加购推荐'),
 ('Book, modify and cancel reservations', '预订、修改和取消订位'),
 ('Phone waitlist check-in: join, check and remove', '电话排队登记：加入、查询和移除'),
]
BUSINESS = [
 ('Full AI Digital Acceleration service', '完整 AI 数字增长服务'),
 ('Full Advanced AI Phone Ordering plan', '完整高级 AI 电话接单方案'),
]
PRO = [
 ('Full AI Business plan', '完整 AI Business 方案'),
 ('AI-automated social review monitoring, replies and reporting', 'AI 自动化社交评价监测、回复和报告'),
 ('AI-automated sales promotions and campaigns on supported AI platforms', '在支持的 AI 平台上自动开展促销与营销活动'),
 ('AI-platform integration optimization and maintenance', 'AI 平台集成优化与维护'),
 ('AI-automated website sales promotions and campaigns', 'AI 自动化网站促销与营销活动'),
 ('AI-automated website optimization and maintenance', 'AI 自动化网站优化与维护'),
 ('Real-time website and AI-platform analytics', '实时网站与 AI 平台数据分析'),
]
WHITE = [
 ('Full Business Pro plan', '完整 Business Pro 方案'),
 ('Dedicated account manager', '专属客户经理'),
 ('Hands-on onboarding and guided setup', '全程协助开通与配置指导'),
 ('Owner AI assistant with multi-location management', '支持多门店管理的店主 AI 助手'),
 ('AI-assisted menu design and optimization', 'AI 辅助菜单设计与优化'),
 ('Monthly competitive analysis', '每月竞争分析'),
 ('AI-managed guest CRM and customer profiles', 'AI 管理的顾客 CRM 与档案'),
 ('AI-automated social content drafts and post generation', 'AI 自动生成社交内容草稿与帖子'),
 ('Finished posters, brochures and offer graphics', '制作海报、宣传册与优惠活动图片'),
 ('Social content preparation and scheduling', '社交内容制作与发布排期'),
 ('Monthly planning and performance review', '每月规划与成效复盘'),
]
CUSTOM = [
 ('Multi-location management and reporting', '多门店管理与报表'),
 ('Custom POS and platform integrations', '定制 POS 与平台集成'),
 ('Tailored voice and language configuration', '定制语音与语言配置'),
 ('Implementation and onboarding plan', '专属实施与开通计划'),
 ('Support and service terms agreed with your team', '与您的团队商定支持与服务条款'),
]
PLANS = [
 dict(id='phone', name=('AI Phone Ordering Assistant','AI 电话接单助手'), type='percent', features=PHONE,
      description=('Every call answered. Pickup orders taken, confirmed and connected to your restaurant.','接听每一通来电，处理自取订单、确认需求并连接餐厅流程。'),
      caption=('of phone sales','电话订单销售额'), product='phone'),
 dict(id='advanced-phone', name=('Advanced AI Phone Ordering','高级 AI 电话接单'), type='fixed', monthly=99, features=ADVANCED_PHONE,
      description=('All the phone ordering essentials, plus personalized service, repeat orders, reservations and phone waitlists.','包含基础电话接单的全部功能，并提供个性化服务、快速复购、订位与电话排队。'),
      product='phone'),
 dict(id='digital', name=('AI Digital Acceleration','AI 数字增长'), type='percent', features=DIGITAL,
      description=('Your own ordering website and conversational ordering channels, connected to your POS.','专属点餐网站与 AI 对话点餐渠道，连接您的 POS。'),
      caption=('of digital sales','数字订单销售额'), product='assistant'),
 dict(id='business', name=('AI Business','AI Business'), type='subscription', annual=199, monthly=249, features=BUSINESS,
      description=('Bring phone and digital together. Help guests return, reorder and book their next visit.','整合电话与数字点餐，帮助顾客复购、快速下单并预订下次到店。'),
      product='both', featured=True),
 dict(id='pro', name=('Business Pro','Business Pro'), type='subscription', annual=399, monthly=499, features=PRO,
      description=('Turn your ordering channels into a growth engine with AI-powered reputation and marketing tools.','通过 AI 评价管理与营销工具，让点餐渠道带来更多增长。'),
      product='both'),
 dict(id='white', name=('White Glove','White Glove 全程服务'), type='coming', features=WHITE,
      description=('A dedicated partner for your restaurant, from hands-on onboarding to ongoing creative and strategy.','从协助开通到持续的设计与策略支持，为您的餐厅提供专属服务。'),
      product='unsure'),
 dict(id='custom', name=('Custom','定制方案'), type='custom', features=CUSTOM,
      description=('Built around the way your group operates, with tailored integrations, terms and multi-location pricing.','围绕餐饮集团运营方式，提供定制集成、服务条款与多门店报价。'),
      feature_label=('A plan designed with you:','共同制定适合您的方案：'), product='unsure'),
]

def render(zh=False):
    n = int(zh)
    def t(en, cn): return cn if zh else en
    cards=[]
    for plan in PLANS:
        name=escape(plan['name'][n]); kind=plan['type']
        badge = t('Recommended','推荐方案') if plan.get('featured') else t('Coming soon','即将推出') if kind=='coming' else t('Individual service','单项服务') if kind=='percent' else t('Tailored to you','专属定制') if kind=='custom' else t('Complete package','组合方案')
        if kind=='percent':
            amount='2%'; unit=plan['caption'][n]
            billing=t('No monthly subscription.','无月费。')
            fee=t('Only on completed '+('phone' if plan['id']=='phone' else 'digital')+' orders.','仅按已完成的'+('电话' if plan['id']=='phone' else '数字')+'订单收费。')
        elif kind=='fixed':
            amount='$'+str(plan['monthly']); unit=t('/month','/月')
            billing=t('Billed monthly.','按月支付。')
            fee=t('No phone-order commission. Replaces the 2% phone-order fee.','电话订单不收佣金，取代 2% 电话订单费。')
        elif kind=='subscription':
            amount='$'+str(plan['annual']); unit=t('/month','/月')
            billing=t(f"${plan['annual']*12:,} billed annually. Or ${plan['monthly']}/month monthly.",f"按年支付 ${plan['annual']*12:,}。按月支付为 ${plan['monthly']}/月。")
            fee=t('Plus 2% digital sales. No phone commission.','另收数字订单销售额的 2%。电话订单不收佣金。')
        elif kind=='coming':
            amount=t('From $1,499','起价 $1,499'); unit=t('/month','/月')
            billing=t('Planned pricing. Not available to activate yet.','计划价格，暂未开放开通。')
            fee=t('Plus 2% digital sales. No phone commission.','另收数字订单销售额的 2%。电话订单不收佣金。')
        else:
            amount=t('Custom','定制报价');unit=''
            billing=t('Volume pricing for multi-location groups.','适用于多门店集团的规模定价。')
            fee=t('Subscription and order fees quoted together.','订阅与订单费用一并报价。')
        attrs = f' data-annual="{plan["annual"]}" data-monthly="{plan["monthly"]}"' if kind=='subscription' else ''
        billing_attr = ' data-pricing-billing="monthly"' if kind=='fixed' else ''
        action = f'<button class="pricing-cta" type="button" disabled>{t("Coming soon","即将推出")}</button>' if kind=='coming' else f'<a class="pricing-cta" href="#message" data-inquiry="demo" data-product="{plan["product"]}" data-pricing-plan="{escape(plan["name"][0])}"{billing_attr}>{t("Talk to sales","联系销售") if kind=="custom" else t("Request a demo","预约演示")}</a>'
        inherited_count = {'advanced-phone':1, 'business':2, 'pro':1, 'white':1}.get(plan['id'],0)
        if inherited_count:
            inherited = ''.join('<li>'+escape(item[n])+'</li>' for item in plan['features'][:inherited_count])
            additions = ''.join('<li>'+escape(item[n])+'</li>' for item in plan['features'][inherited_count:])
            feature_markup = f'''<div class="pricing-inherited"><p class="pricing-inherited-label">{t('Already included','完整包含')}</p><ul>{inherited}</ul></div>
 <div class="pricing-additions"><p class="pricing-additions-label">{t('Added in this plan','此方案新增')}</p><ul>{additions}</ul></div>'''
            if not additions:
                feature_markup = f'<div class="pricing-inherited"><p class="pricing-inherited-label">{t("Already included","完整包含")}</p><ul>{inherited}</ul></div>'
        else:
            feature_markup = f'''<p class="pricing-feature-label">{plan.get('feature_label',('Your service:','服务内容：'))[n]}</p><ul>{''.join('<li>'+escape(item[n])+'</li>' for item in plan['features'])}</ul>'''
        cards.append(f'''<article class="pricing-card{' pricing-card-featured' if plan.get('featured') else ''}{' pricing-card-upcoming' if kind=='coming' else ''}" aria-labelledby="plan-{plan['id']}">
 <div class="pricing-card-heading"><span class="pricing-badge">{badge}</span><h3 id="plan-{plan['id']}">{name}</h3></div>
 <div class="pricing-cost"><div class="pricing-price"><span class="pricing-amount"{attrs}>{amount}</span><span class="pricing-unit">{unit}</span></div><p class="pricing-billing"{attrs}>{billing}</p><p class="pricing-fee">{fee}</p></div>
 <p class="pricing-description">{plan['description'][n]}</p>
 <div class="pricing-features">{feature_markup}</div>
 {action}
</article>''')
    return f'''<section id="pricing" class="pricing-section" aria-labelledby="pricing-title" data-locale="{'zh' if zh else 'en'}">
 <div class="pricing-wrap">
  <div class="pricing-heading"><div><p class="pricing-eyebrow">{t('SERVIIO PRICING','SERVIIO 价格方案')}</p><h2 id="pricing-title">{t('Start with one service.<br><span>Grow with the whole team.</span>','从单项服务开始。<br><span>与 Serviio 一起成长。</span>')}</h2><p class="pricing-intro">{t('Phone, digital, or a plan that brings it all together. Choose what your restaurant needs today.','电话、数字点餐，或整合两者的组合方案。选择餐厅现在需要的服务。')}</p></div><div class="pricing-billing-control" role="group" aria-label="{t('Billing frequency','付款周期')}"><button type="button" data-billing="annual" aria-pressed="true">{t('Yearly','按年支付')}<span>{t('Save up to 20%','节省约 20%')}</span></button><button type="button" data-billing="monthly" aria-pressed="false">{t('Monthly','按月支付')}</button></div></div>
  <div class="pricing-navigation"><p>{t('Seven ways to work with Serviio. Scroll to explore.','七种合作方式，滑动浏览全部方案。')}</p><div class="pricing-scroll-controls"><button type="button" data-pricing-direction="-1" aria-label="{t('Previous pricing plans','前面的方案')}">{t('Previous','上一组')}</button><button type="button" data-pricing-direction="1" aria-label="{t('Next pricing plans','后面的方案')}">{t('Next','下一组')}</button></div></div>
  <div class="pricing-track" tabindex="0" role="region" aria-label="{t('Pricing plans, scroll horizontally to explore all seven','价格方案，可左右滚动查看全部七种方案')}">{''.join(cards)}</div>
  <p class="pricing-position" aria-live="polite" aria-atomic="true"></p>
  <div class="pricing-footnotes"><p><strong>{t('Clear fees. Connected channels.','费用清楚，渠道互联。')}</strong> {t('USD per restaurant location. Advanced AI Phone Ordering is $99/month with no phone-order commission. The 2% digital fee covers website and AI-platform orders; a phone order is not charged again as a digital order. Payment processing, delivery, ad spend and paid third-party subscriptions are separate.','以美元按餐厅门店计价。高级 AI 电话接单为 $99/月，电话订单不收佣金。2% 数字订单费适用于网站与 AI 平台订单；电话订单不会再按数字订单重复收费。支付处理、配送、广告支出及付费第三方订阅另计。')}</p><p>{t('Pricing preview. Plan availability, phone usage allowances, supported POS integrations and feature readiness are confirmed before activation. ChatGPT, Claude, reservations, review replies and campaign automation depend on supported access and restaurant authorization. White Glove is coming soon.','方案价格预览。开通前确认方案可用性、电话用量、POS 对接与功能就绪情况。ChatGPT、Claude、订位、评价回复及营销自动化依赖支持的接口与餐厅授权。White Glove 即将推出。')}</p></div>
 </div>
</section>'''

def update():
    for file, zh in [('index.html',False),('zh/index.html',True)]:
        path=ROOT/file; html=path.read_text()
        start=html.index('    <section id="pricing"')
        end=html.index('    <section class="home-demo"',start)
        section=render(zh)
        booking='/zh/book-demo/' if zh else '/book-demo/'
        if f'href="{booking}"' in html[start:end]:
            section=section.replace('href="#message"', f'href="{booking}"')
        html=html[:start]+'    '+section+'\n\n'+html[end:]
        if '/assets/css/pricing.css' not in html:
            html=html.replace('</head>','    <link rel="stylesheet" href="/assets/css/pricing.css?v=20261121">\n</head>')
        if '/assets/js/pricing.js' not in html:
            html=html.replace('</body>','    <script src="/assets/js/pricing.js?v=20261121"></script>\n</body>')
        old = '无合约、无取消费。免费试用结束后，仅对已提交订单收取 2% 的费用；您可选择由顾客支付或自行承担，并可随时取消。我们会在 24 小时内把号码转回您原来的线路。' if zh else "No contracts, no cancellation fees. After your free trial, the 2% fee applies only to submitted orders. You can pass it to customers or absorb it, and you can cancel anytime. We'll forward your number back to your old line within 24 hours."
        new = '单项电话与数字服务按相关渠道已完成订单收费 2%，无月费。AI Business 和 Business Pro 可选择按年或按月支付，另收数字订单销售额的 2%。年付周期、用量、开通和取消条款会在开通前确认。White Glove 即将推出，定制方案另行报价。' if zh else 'Individual phone and digital services charge 2% on completed orders in the relevant channel, with no monthly subscription. AI Business and Business Pro offer yearly or monthly billing plus 2% digital sales. Billing periods, usage, activation and cancellation terms are confirmed before activation. White Glove is coming soon; Custom plans are quoted separately.'
        previous = new
        new = new.replace('AI Business 和 Business Pro 可选择', '高级 AI 电话接单为 $99/月，取代 2% 电话订单费，不收电话订单佣金。AI Business 包含完整高级 AI 电话接单方案与 AI 数字增长服务。AI Business 和 Business Pro 可选择') if zh else new.replace('AI Business and Business Pro offer', 'Advanced AI Phone Ordering costs $99/month with no phone-order commission, replacing the 2% phone-order fee. AI Business includes the full Advanced AI Phone Ordering plan and AI Digital Acceleration service. AI Business and Business Pro offer')
        html=html.replace(old,new).replace(previous,new)
        html=html.replace('<span>月费与开通费</span>','<span>单项电话服务月费</span>') if zh else html.replace('<span>Monthly &amp; setup fees</span>','<span>Phone-only subscription</span>')
        html=html.replace('/assets/js/pricing.js?v=20261121', '/assets/js/pricing.js?v=20261130')
        html=html.replace('/assets/css/pricing.css?v=20261121', '/assets/css/pricing.css?v=20261130b')
        path.write_text(html)

if __name__=='__main__': update()
