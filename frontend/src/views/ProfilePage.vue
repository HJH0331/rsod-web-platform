<template>
  <div class="profile-page page-shell">
    <section class="profile-hero rs-card">
      <div class="profile-main">
        <el-avatar :size="88" class="profile-avatar">
          <img
            src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png"
            alt="用户头像"
          />
        </el-avatar>

        <div class="profile-copy">
          <div class="profile-name-row">
            <h1 class="profile-name">示例用户</h1>
            <span class="role-badge">普通用户</span>
          </div>
          <p class="profile-desc">
            负责遥感目标检测任务提交、结果复核与模型效果反馈，可在此查看个人使用情况与账户信息。
          </p>

          <div class="profile-tags">
            <span class="profile-tag">注册时间：2024-11-18</span>
            <span class="profile-tag">当前模型偏好：pest-v1</span>
            <span class="profile-tag">最近登录：今天 00:40</span>
          </div>
        </div>
      </div>

      <div class="profile-actions">
        <el-button>
          <el-icon><Edit /></el-icon>
          编辑资料
        </el-button>
        <el-button type="primary">
          <el-icon><Setting /></el-icon>
          账户设置
        </el-button>
      </div>
    </section>

    <section class="stats-grid">
      <div class="stat-card rs-card">
        <div class="stat-icon primary">
          <el-icon><DataAnalysis /></el-icon>
        </div>
        <div class="stat-value">128</div>
        <div class="stat-label">总检测次数</div>
      </div>

      <div class="stat-card rs-card">
        <div class="stat-icon success">
          <el-icon><Aim /></el-icon>
        </div>
        <div class="stat-value">892</div>
        <div class="stat-label">累计检测目标</div>
      </div>

      <div class="stat-card rs-card">
        <div class="stat-icon warning">
          <el-icon><CircleCheck /></el-icon>
        </div>
        <div class="stat-value">98.5%</div>
        <div class="stat-label">检测成功率</div>
      </div>

      <div class="stat-card rs-card">
        <div class="stat-icon violet">
          <el-icon><Calendar /></el-icon>
        </div>
        <div class="stat-value">12</div>
        <div class="stat-label">累计使用天数</div>
      </div>
    </section>

    <section class="profile-grid">
      <div class="activity-card rs-card">
        <div class="panel-head">
          <div>
            <div class="panel-title">最近活动</div>
            <div class="panel-subtitle">展示近期检测任务与账户操作记录</div>
          </div>
        </div>

        <div class="activity-list">
          <div v-for="item in activities" :key="item.id" class="activity-item">
            <div class="activity-dot" :class="item.type"></div>
            <div class="activity-content">
              <div class="activity-title">{{ item.title }}</div>
              <div class="activity-desc">{{ item.description }}</div>
            </div>
            <div class="activity-time">{{ item.time }}</div>
          </div>
        </div>
      </div>

      <div class="side-column">
        <div class="account-card rs-card">
          <div class="panel-title">账户信息</div>
          <div class="info-list">
            <div class="info-row">
              <span class="info-label">用户名</span>
              <span class="info-value">demo_user</span>
            </div>
            <div class="info-row">
              <span class="info-label">邮箱</span>
              <span class="info-value">demo@rsod.ai</span>
            </div>
            <div class="info-row">
              <span class="info-label">所属团队</span>
              <span class="info-value">遥感算法实验组</span>
            </div>
            <div class="info-row">
              <span class="info-label">账户状态</span>
              <span class="status-pill">正常</span>
            </div>
          </div>
        </div>

        <div class="preference-card rs-card">
          <div class="panel-title">使用偏好</div>
          <div class="preference-list">
            <div class="preference-item">
              <span>默认检测模型</span>
              <strong>pest-v1</strong>
            </div>
            <div class="preference-item">
              <span>结果展示模式</span>
              <strong>并排对比</strong>
            </div>
            <div class="preference-item">
              <span>消息通知</span>
              <strong>已开启</strong>
            </div>
            <div class="preference-item">
              <span>AI 助手功能</span>
              <strong>可用</strong>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import {
  Aim,
  Calendar,
  CircleCheck,
  DataAnalysis,
  Edit,
  Setting,
} from "@element-plus/icons-vue";

const activities = [
  {
    id: 1,
    title: "完成单图检测任务",
    description: "上传 industrial_zone.jpg 并成功识别 5 个目标。",
    time: "今天 00:22",
    type: "success",
  },
  {
    id: 2,
    title: "查看历史检测记录",
    description: "筛选并导出了 shipyard_batch.zip 的检测结果。",
    time: "昨天 21:30",
    type: "primary",
  },
  {
    id: 3,
    title: "访问目标检测库",
    description: "检索“油罐”并查看目标类别说明。",
    time: "昨天 20:18",
    type: "warning",
  },
  {
    id: 4,
    title: "使用 AI 智能问答",
    description: "咨询“如何理解检测结果中的置信度”。",
    time: "昨天 19:46",
    type: "violet",
  },
];
</script>

<style scoped>
.profile-page {
  padding: 4px 0 20px;
}

.profile-hero {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
  padding: 26px 28px;
}

.profile-main {
  display: flex;
  align-items: center;
  gap: 20px;
}

.profile-avatar {
  flex-shrink: 0;
  border: 4px solid rgba(255, 255, 255, 0.95);
  box-shadow: 0 18px 34px rgba(15, 23, 42, 0.08);
}

.profile-copy {
  max-width: 760px;
}

.profile-name-row {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.profile-name {
  margin: 0;
  font-size: 28px;
  font-weight: 800;
  color: var(--text-primary);
}

.role-badge {
  display: inline-flex;
  align-items: center;
  min-height: 30px;
  padding: 0 12px;
  border-radius: 999px;
  background: var(--primary-light);
  color: var(--primary-dark);
  font-size: 12px;
  font-weight: 700;
}

.profile-desc {
  margin: 12px 0 0;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.8;
}

.profile-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 16px;
}

.profile-tag {
  display: inline-flex;
  align-items: center;
  min-height: 34px;
  padding: 0 12px;
  border-radius: 999px;
  background: var(--surface-soft);
  color: var(--text-secondary);
  font-size: 12px;
  font-weight: 600;
}

.profile-actions {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
}

.stat-card {
  padding: 22px;
}

.stat-icon {
  width: 52px;
  height: 52px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 22px;
}

.stat-icon.primary {
  background: rgba(59, 130, 246, 0.12);
  color: #3b82f6;
}

.stat-icon.success {
  background: rgba(47, 190, 106, 0.12);
  color: #2fbe6a;
}

.stat-icon.warning {
  background: rgba(245, 158, 11, 0.14);
  color: #f59e0b;
}

.stat-icon.violet {
  background: rgba(139, 92, 246, 0.14);
  color: #8b5cf6;
}

.stat-value {
  margin-top: 18px;
  font-size: 30px;
  font-weight: 800;
  color: var(--text-primary);
}

.stat-label {
  margin-top: 8px;
  font-size: 14px;
  color: var(--text-secondary);
}

.profile-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.5fr) minmax(320px, 0.9fr);
  gap: 20px;
  align-items: start;
}

.activity-card,
.account-card,
.preference-card {
  padding: 24px;
}

.side-column {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.panel-head {
  margin-bottom: 18px;
}

.panel-title {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-primary);
}

.panel-subtitle {
  margin-top: 6px;
  font-size: 13px;
  color: var(--text-secondary);
}

.activity-list {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.activity-item {
  display: grid;
  grid-template-columns: 14px minmax(0, 1fr) auto;
  gap: 14px;
  align-items: start;
  padding: 16px 0;
  border-bottom: 1px solid var(--border-light);
}

.activity-item:last-child {
  border-bottom: 0;
  padding-bottom: 0;
}

.activity-dot {
  width: 10px;
  height: 10px;
  margin-top: 8px;
  border-radius: 50%;
}

.activity-dot.success {
  background: #2fbe6a;
}

.activity-dot.primary {
  background: #3b82f6;
}

.activity-dot.warning {
  background: #f59e0b;
}

.activity-dot.violet {
  background: #8b5cf6;
}

.activity-title {
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
}

.activity-desc {
  margin-top: 6px;
  font-size: 13px;
  line-height: 1.7;
  color: var(--text-secondary);
}

.activity-time {
  white-space: nowrap;
  color: var(--text-placeholder);
  font-size: 12px;
}

.info-list,
.preference-list {
  display: flex;
  flex-direction: column;
  gap: 14px;
  margin-top: 18px;
}

.info-row,
.preference-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  padding: 14px 16px;
  border-radius: 16px;
  background: var(--surface-soft);
}

.info-label,
.preference-item span {
  font-size: 13px;
  color: var(--text-secondary);
}

.info-value,
.preference-item strong {
  font-size: 14px;
  font-weight: 700;
  color: var(--text-primary);
  text-align: right;
}

.status-pill {
  display: inline-flex;
  align-items: center;
  min-height: 30px;
  padding: 0 12px;
  border-radius: 999px;
  background: var(--success-bg);
  color: var(--success-text);
  font-size: 12px;
  font-weight: 700;
}

@media (max-width: 1280px) {
  .profile-hero,
  .profile-grid {
    flex-direction: column;
    grid-template-columns: 1fr;
    align-items: stretch;
  }

  .stats-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 860px) {
  .profile-main,
  .profile-hero {
    flex-direction: column;
    align-items: flex-start;
  }

  .stats-grid {
    grid-template-columns: 1fr;
  }

  .activity-item,
  .info-row,
  .preference-item {
    grid-template-columns: 1fr;
    flex-direction: column;
    align-items: flex-start;
  }

  .activity-time,
  .info-value,
  .preference-item strong {
    text-align: left;
  }
}
</style>
