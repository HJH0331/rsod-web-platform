<template>
  <div class="header-container">
    <div class="breadcrumbs">
      <div class="breadcrumb-home">
        <el-icon><House /></el-icon>
      </div>
      <span class="breadcrumb-separator">/</span>
      <span class="breadcrumb-text">工作台</span>
      <span class="breadcrumb-separator">/</span>
      <span class="breadcrumb-current">智能检测</span>
    </div>

    <div class="header-actions">
      <div class="status-chip">
        <span class="status-dot"></span>
        检测服务正常
      </div>

      <div class="icon-group">
        <div class="action-icon">
          <el-icon><Grid /></el-icon>
        </div>
        <div class="action-icon">
          <el-icon><Bell /></el-icon>
        </div>
        <div class="action-icon">
          <el-icon><QuestionFilled /></el-icon>
        </div>
      </div>

      <div class="user-card">
        <el-avatar class="user-avatar" size="38">
          <img
            src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png"
            alt="用户头像"
          />
        </el-avatar>
        <div class="user-info">
          <div class="user-name">Lily</div>
          <div class="user-role">普通用户</div>
        </div>
        <el-icon class="dropdown-icon"><CaretBottom /></el-icon>
      </div>
    </div>
  </div>
</template>

<script setup>
import { Grid, Bell, QuestionFilled, CaretBottom, House } from "@element-plus/icons-vue";
</script>

<style scoped>
.header-container {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.breadcrumbs {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}

.breadcrumb-home {
  width: 34px;
  height: 34px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--surface-soft);
  color: var(--primary-color);
  flex-shrink: 0;
}

.breadcrumb-separator {
  color: var(--text-placeholder);
  font-size: 13px;
}

.breadcrumb-text {
  font-size: 14px;
  color: var(--text-secondary);
}

.breadcrumb-current {
  font-size: 14px;
  font-weight: 700;
  color: var(--text-primary);
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-left: auto;
}

.status-chip {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 40px;
  padding: 0 16px;
  border-radius: 999px;
  background: var(--success-bg);
  color: var(--success-text);
  font-size: 13px;
  font-weight: 700;
  white-space: nowrap;
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--success-text);
  box-shadow: 0 0 0 4px rgba(98, 186, 77, 0.12);
}

.icon-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.action-icon {
  width: 40px;
  height: 40px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #fff;
  border: 1px solid rgba(231, 239, 233, 0.95);
  color: var(--text-secondary);
  cursor: pointer;
  transition:
    transform 0.2s ease,
    color 0.2s ease,
    box-shadow 0.2s ease;
}

.action-icon:hover {
  transform: translateY(-1px);
  color: var(--primary-color);
  box-shadow: var(--shadow-soft);
}

.user-card {
  display: flex;
  align-items: center;
  gap: 10px;
  min-height: 48px;
  padding: 5px 8px 5px 6px;
  border-radius: 18px;
  background: #fff;
  border: 1px solid rgba(231, 239, 233, 0.95);
  box-shadow: 0 6px 18px rgba(31, 41, 55, 0.04);
  cursor: pointer;
}

.user-avatar {
  flex-shrink: 0;
}

.user-info {
  line-height: 1.25;
}

.user-name {
  font-size: 14px;
  font-weight: 700;
  color: var(--text-primary);
}

.user-role {
  margin-top: 2px;
  font-size: 12px;
  color: var(--text-secondary);
}

.dropdown-icon {
  color: var(--text-placeholder);
  font-size: 12px;
}

@media (max-width: 960px) {
  .header-container {
    flex-wrap: wrap;
  }

  .header-actions {
    width: 100%;
    justify-content: flex-end;
  }

  .status-chip {
    display: none;
  }
}
</style>
