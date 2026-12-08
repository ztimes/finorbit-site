<template>
  <div>
    <section class="detail-hero theme-midnight" style="padding:60px 0">
      <div class="container">
        <div class="crumb">首页 / 关于我们</div>
        <div class="section-kicker" style="color:#6dd3ff">About FINORBIT</div>
        <h1 style="font-size:36px">连接全球金融科技力量</h1>
        <p class="lead">FINORBIT（星轨金融科技展）是一个自创的演示品牌，聚焦支付创新、数字资产与智能风控。本站所有内容均为虚构。</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="section-head center">
          <div class="section-kicker">Our Mission</div>
          <h2 class="section-title">连接 · 探索 · 共创</h2>
          <p class="section-sub">我们把创业者、投资机构与技术团队带到同一张议程表上，用清晰的对话连接不同市场，用开放的姿态探索金融科技的下一轨道。</p>
        </div>
        <div class="stats-grid" style="margin-top:20px">
          <div class="stat-item"><div class="num">2024</div><div class="label">品牌创立（虚构）</div></div>
          <div class="stat-item"><div class="num">18<em>/42</em></div><div class="label">覆盖国家 / 城市</div></div>
          <div class="stat-item"><div class="num">120<em>+</em></div><div class="label">举办场次</div></div>
          <div class="stat-item"><div class="num">2600<em>+</em></div><div class="label">参展企业</div></div>
        </div>
      </div>
    </section>
    <section class="section bg">
      <div class="container">
        <div class="section-head"><div class="section-kicker">What We Do</div><h2 class="section-title">我们做什么</h2></div>
        <div class="event-grid">
          <div class="panel"><div class="logo-tile theme-ocean">会</div><h3 style="color:var(--navy)">全球峰会</h3><p style="color:var(--muted);line-height:1.9;font-size:14px">在上海、新加坡、迪拜、中国香港、伦敦等城市举办峰会，连接参展企业与专业观众。</p></div>
          <div class="panel"><div class="logo-tile theme-violet">谈</div><h3 style="color:var(--navy)">轨道对话</h3><p style="color:var(--muted);line-height:1.9;font-size:14px">通过高端访谈与圆桌讨论，记录支付创新、跨境结算、智能风控等前沿议题的多元观点。</p></div>
          <div class="panel"><div class="logo-tile theme-aurora">连</div><h3 style="color:var(--navy)">商机连接</h3><p style="color:var(--muted);line-height:1.9;font-size:14px">以沙龙与商务对接等形式，为行业团队搭建高质量、可信赖的交流场景。</p></div>
        </div>
      </div>
    </section>
    <section class="cta-band">
      <div class="container cta-inner">
        <div><h2>加入下一站峰会</h2><p>与来自全球的创业者、投资机构与金融科技企业面对面交流。</p></div>
        <button class="hero-btn primary" @click="$router.push('/register')">立即报名 <el-icon><ArrowRight /></el-icon></button>
      </div>
    </section>
  </div>
</template>
