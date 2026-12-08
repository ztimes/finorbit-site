<template>
  <div class="front-shell">
    <header class="site-header">
      <div class="container header-inner">
        <router-link to="/" class="brand">
          <span class="brand-mark">F</span>
          <span><span class="brand-fin">FIN</span><span class="brand-orbit">ORBIT</span></span>
        </router-link>
        <nav class="main-nav">
          <router-link to="/" :class="{ active: route.path === '/' }">首页</router-link>
          <router-link to="/events" :class="{ active: route.path.startsWith('/events') }">全球峰会</router-link>
          <router-link to="/news" :class="{ active: route.path.startsWith('/news') }">展商新闻</router-link>
          <router-link to="/exhibitors" :class="{ active: route.path === '/exhibitors' }">参展企业</router-link>
          <router-link to="/about" :class="{ active: route.path === '/about' }">关于我们</router-link>
        </nav>
        <div class="header-actions">
          <el-dropdown trigger="click">
            <el-button link class="mobile-menu-btn" style="display:none">菜单<i class="el-icon-arrow-down" /></el-button>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item><router-link to="/events">全球峰会</router-link></el-dropdown-item>
                <el-dropdown-item><router-link to="/news">展商新闻</router-link></el-dropdown-item>
                <el-dropdown-item><router-link to="/exhibitors">参展企业</router-link></el-dropdown-item>
                <el-dropdown-item><router-link to="/about">关于我们</router-link></el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
          <el-button type="primary" size="small" @click="$router.push('/register')">立即报名</el-button>
        </div>
      </div>
    </header>

    <router-view />

    <footer class="site-footer">
      <div class="container">
        <div class="footer-grid">
          <div>
            <div class="brand" style="color:#fff; margin-bottom:14px">
              <span class="brand-mark">F</span>
              <span><span style="color:#fff">FIN</span><span style="color:#6dd3ff">ORBIT</span></span>
            </div>
            <p>FINORBIT（星轨金融科技展）是一个自创的演示品牌，<br />聚焦支付创新、数字资产与智能风控的行业连接。</p>
          </div>
          <div>
            <h4>活动</h4>
            <router-link to="/events">全球峰会</router-link>
            <router-link to="/register">报名参会</router-link>
            <router-link to="/exhibitors">参展商名录</router-link>
          </div>
          <div>
            <h4>资讯</h4>
            <router-link to="/news">展商新闻</router-link>
            <router-link to="/news">高端访谈</router-link>
            <router-link to="/news">行业观察</router-link>
          </div>
          <div>
            <h4>关于</h4>
            <router-link to="/about">关于 FINORBIT</router-link>
            <router-link to="/about">联系我们</router-link>
          </div>
        </div>
        <div class="footer-bottom">
          <span>© 2026 FINORBIT · 星轨金融科技展（虚构演示品牌，数据均为编造）</span>
          <span>连接 · 探索 · 共创</span>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { useRoute } from 'vue-router'
const route = useRoute()
</script>
