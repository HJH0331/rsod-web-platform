<template>
  <div class="sidebar-container">
    <div class="brand-section">
      <div class="brand-mark">
        <el-icon :size="22"><Monitor /></el-icon>
      </div>
      <div class="brand-text">
        <div class="brand-title">遥感目标识别平台</div>
        <div class="brand-subtitle">多场景影像 · 精准识别</div>
      </div>
    </div>

    <div class="section-caption">功能导航</div>

    <div class="nav-menu">
      <div
        v-for="item in menuList"
        :key="item.path"
        class="nav-item"
        :class="{ active: currentPath === item.path }"
        @click="handleMenuClick(item)"
      >
        <div class="nav-icon-wrap">
          <el-icon :size="18" class="nav-icon">
            <component :is="item.icon" />
          </el-icon>
        </div>
        <div class="nav-copy">
          <span class="nav-text">{{ item.name }}</span>
          <span class="nav-desc">{{ item.desc }}</span>
        </div>
      </div>
    </div>

    <div class="sidebar-footer">
      <div class="footer-card">
        <div class="footer-title">系统状态</div>
        <div class="footer-status">
          <span class="status-dot"></span>
          推理服务运行正常
        </div>
        <div class="footer-desc">支持单图检测、目标库检索与结果追踪分析</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from "vue";
import { useRouter, useRoute } from "vue-router";
import {
  Monitor,
  Picture,
  Clock,
  ChatDotRound,
  DataLine,
  User,
} from "@element-plus/icons-vue";

const router = useRouter();
const route = useRoute();

const menuList = [
  {
    name: "智能检测",
    desc: "上传影像并实时查看结果",
    icon: Picture,
    path: "/detection",
  },
  {
    name: "历史记录",
    desc: "查看已完成的检测任务",
    icon: Clock,
    path: "/history",
  },
  {
    name: "AI 问答",
    desc: "获取遥感识别辅助建议",
    icon: ChatDotRound,
    path: "/qa",
  },
  {
    name: "目标库",
    desc: "浏览支持识别的目标类型",
    icon: DataLine,
    path: "/targets",
  },
  {
    name: "个人中心",
    desc: "管理账户资料与使用概览",
    icon: User,
    path: "/profile",
  },
];

const currentPath = computed(() => route.path);

const handleMenuClick = (item) => {
  if (route.path !== item.path) {
    router.push(item.path);
  }
};
</script>

<style scoped>
.sidebar-container {
  height: 100%;
  display: flex;
  flex-direction: column;
  padding: 24px 18px 18px;
  color: var(--text-primary);
}

.brand-section {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 6px 6px 20px;
  border-bottom: 1px solid rgba(231, 239, 233, 0.9);
}

.brand-mark {
  width: 48px;
  height: 48px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  background: linear-gradient(135deg, var(--primary-color), #409eff);
  box-shadow: 0 12px 24px rgba(47, 190, 106, 0.22);
  flex-shrink: 0;
}

.brand-text {
  min-width: 0;
}

.brand-title {
  font-size: 17px;
  font-weight: 700;
  line-height: 1.3;
  color: var(--text-primary);
}

.brand-subtitle {
  margin-top: 4px;
  font-size: 12px;
  color: var(--text-secondary);
  letter-spacing: 0.02em;
}

.section-caption {
  margin: 22px 8px 12px;
  font-size: 12px;
  font-weight: 700;
  color: var(--text-placeholder);
  letter-spacing: 0.08em;
}

.nav-menu {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 14px;
  border-radius: 18px;
  cursor: pointer;
  border: 1px solid transparent;
  transition:
    transform 0.2s ease,
    box-shadow 0.2s ease,
    background-color 0.2s ease,
    border-color 0.2s ease;
}

.nav-item:hover {
  background: rgba(47, 190, 106, 0.06);
  border-color: rgba(47, 190, 106, 0.12);
  transform: translateX(2px);
}

.nav-item.active {
  background: linear-gradient(
    135deg,
    rgba(47, 190, 106, 0.14),
    rgba(64, 158, 255, 0.08)
  );
  border-color: rgba(47, 190, 106, 0.2);
  box-shadow: 0 10px 22px rgba(47, 190, 106, 0.09);
}

.nav-icon-wrap {
  width: 42px;
  height: 42px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f4f7f5;
  color: var(--text-secondary);
  flex-shrink: 0;
  transition:
    background-color 0.2s ease,
    color 0.2s ease;
}

.nav-item.active .nav-icon-wrap {
  background: #ffffff;
  color: var(--primary-color);
}

.nav-copy {
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.nav-text {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-primary);
}

.nav-desc {
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.4;
}

.sidebar-footer {
  margin-top: auto;
  padding-top: 18px;
}

.footer-card {
  padding: 18px 16px;
  border-radius: 20px;
  background: linear-gradient(180deg, #f6fbf7 0%, #ffffff 100%);
  border: 1px solid rgba(231, 239, 233, 0.95);
}

.footer-title {
  font-size: 13px;
  font-weight: 700;
  color: var(--text-primary);
}

.footer-status {
  margin-top: 10px;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: var(--primary-dark);
  font-size: 13px;
  font-weight: 600;
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--primary-color);
  box-shadow: 0 0 0 4px rgba(47, 190, 106, 0.12);
}

.footer-desc {
  margin-top: 10px;
  font-size: 12px;
  line-height: 1.6;
  color: var(--text-secondary);
}
</style>
