<template>
  <div class="history-page page-shell">
    <section class="overview-card rs-card">
      <div class="page-header-block">
        <h1 class="page-title">检测历史记录</h1>
        <p class="page-subtitle">
          集中查看已完成的检测任务，支持按关键词、状态与任务类型筛选历史结果。
        </p>
      </div>

      <div class="overview-metrics">
        <div class="overview-item">
          <span class="overview-value">{{ historyRecords.length }}</span>
          <span class="overview-label">总任务数</span>
        </div>
        <div class="overview-item">
          <span class="overview-value">{{ completedCount }}</span>
          <span class="overview-label">已完成</span>
        </div>
        <div class="overview-item">
          <span class="overview-value">{{ totalDetectedTargets }}</span>
          <span class="overview-label">累计目标数</span>
        </div>
      </div>
    </section>

    <section class="toolbar-card rs-card">
      <div class="toolbar-row">
        <el-input v-model="searchQuery" placeholder="搜索文件名或任务内容" class="search-input">
          <template #prefix>
            <el-icon><Search /></el-icon>
          </template>
        </el-input>

        <el-select v-model="filterStatus" placeholder="状态筛选" class="filter-select">
          <el-option label="全部状态" value="" />
          <el-option label="检测完成" value="completed" />
          <el-option label="检测中" value="processing" />
          <el-option label="失败" value="failed" />
        </el-select>

        <el-select v-model="filterType" placeholder="类型筛选" class="filter-select">
          <el-option label="全部类型" value="" />
          <el-option label="单图检测" value="single" />
          <el-option label="批量检测" value="batch" />
          <el-option label="文件夹检测" value="folder" />
          <el-option label="视频检测" value="video" />
        </el-select>

        <el-button @click="resetFilters">
          <el-icon><RefreshLeft /></el-icon>
          重置筛选
        </el-button>
      </div>
    </section>

    <section v-if="pagedRecords.length" class="history-list">
      <article v-for="record in pagedRecords" :key="record.id" class="history-card rs-card">
        <div class="record-preview">
          <img :src="record.image" :alt="record.filename" class="preview-image" />
          <div class="status-badge" :class="record.status">
            <el-icon><component :is="getStatusIcon(record.status)" /></el-icon>
            {{ getStatusText(record.status) }}
          </div>
        </div>

        <div class="record-body">
          <div class="record-header">
            <div class="record-title-group">
              <div class="record-filename">{{ record.filename }}</div>
              <div class="record-type">{{ getTypeText(record.type) }}</div>
            </div>
            <div class="record-time">
              <el-icon><Clock /></el-icon>
              {{ record.time }}
            </div>
          </div>

          <div class="record-stats">
            <div class="stat-chip">
              <el-icon><Picture /></el-icon>
              {{ record.count }} 张图片
            </div>
            <div class="stat-chip">
              <el-icon><Aim /></el-icon>
              {{ record.targets }} 个目标
            </div>
            <div class="stat-chip">
              <el-icon><DataAnalysis /></el-icon>
              {{ getStatusText(record.status) }}
            </div>
          </div>

          <div class="record-tags">
            <span v-if="!record.detectedTargets.length" class="empty-tag">暂无目标标签</span>
            <span v-for="tag in record.detectedTargets" :key="tag" class="detected-tag">
              {{ tag }}
            </span>
          </div>
        </div>

        <div class="record-actions">
          <el-button @click="viewRecord(record)">
            <el-icon><Monitor /></el-icon>
            查看
          </el-button>
          <el-button @click="downloadRecord(record)">
            <el-icon><Download /></el-icon>
            下载
          </el-button>
          <el-button type="danger" plain @click="deleteRecord(record)">
            <el-icon><Delete /></el-icon>
            删除
          </el-button>
        </div>
      </article>
    </section>

    <section v-else class="empty-card rs-card">
      <div class="empty-state">
        <el-icon :size="60" class="empty-icon"><Files /></el-icon>
        <div class="empty-title">暂无匹配的检测记录</div>
        <div class="empty-desc">可以清空筛选条件，或前往智能检测页面创建新的检测任务。</div>
        <el-button type="primary" @click="goToDetection">
          <el-icon><Plus /></el-icon>
          开始检测
        </el-button>
      </div>
    </section>

    <section class="pagination-card rs-card">
      <div class="pagination-info">共 {{ totalRecords }} 条记录，当前第 {{ currentPage }} / {{ totalPages }} 页</div>
      <el-pagination
        v-if="totalRecords > 0"
        :total="totalRecords"
        :page-size="pageSize"
        :current-page="currentPage"
        background
        layout="prev, pager, next"
        @current-change="handlePageChange"
      />
    </section>
  </div>
</template>

<script setup>
import { computed, ref, watch } from "vue";
import { useRouter } from "vue-router";
import { ElMessage, ElMessageBox } from "element-plus";
import {
  Aim,
  CircleCheck,
  CircleClose,
  Clock,
  DataAnalysis,
  Delete,
  Download,
  Files,
  Loading,
  Monitor,
  Picture,
  Plus,
  RefreshLeft,
  Search,
} from "@element-plus/icons-vue";

const router = useRouter();

const searchQuery = ref("");
const filterStatus = ref("");
const filterType = ref("");
const currentPage = ref(1);
const pageSize = ref(4);

const historyRecords = ref([
  {
    id: 1,
    filename: "airport_20241201.jpg",
    image:
      "https://images.unsplash.com/photo-1504198453319-5ce911bafcde?auto=format&fit=crop&w=900&q=80",
    type: "single",
    status: "completed",
    time: "2024-12-01 14:30",
    count: 1,
    targets: 3,
    detectedTargets: ["飞机", "机场跑道", "建筑物"],
  },
  {
    id: 2,
    filename: "shipyard_batch.zip",
    image:
      "https://images.unsplash.com/photo-1500375592092-40eb2168fd21?auto=format&fit=crop&w=900&q=80",
    type: "batch",
    status: "completed",
    time: "2024-12-01 10:15",
    count: 15,
    targets: 28,
    detectedTargets: ["船舶", "港口", "集装箱"],
  },
  {
    id: 3,
    filename: "city_area_folder",
    image:
      "https://images.unsplash.com/photo-1473448912268-2022ce9509d8?auto=format&fit=crop&w=900&q=80",
    type: "folder",
    status: "processing",
    time: "2024-11-30 16:45",
    count: 50,
    targets: 0,
    detectedTargets: [],
  },
  {
    id: 4,
    filename: "highway_monitor.mp4",
    image:
      "https://images.unsplash.com/photo-1482192596544-9eb780fc7f66?auto=format&fit=crop&w=900&q=80",
    type: "video",
    status: "completed",
    time: "2024-11-30 09:20",
    count: 1,
    targets: 156,
    detectedTargets: ["汽车", "卡车", "道路"],
  },
  {
    id: 5,
    filename: "wind_farm.jpg",
    image:
      "https://images.unsplash.com/photo-1466611653911-95081537e5b7?auto=format&fit=crop&w=900&q=80",
    type: "single",
    status: "failed",
    time: "2024-11-29 11:00",
    count: 1,
    targets: 0,
    detectedTargets: [],
  },
  {
    id: 6,
    filename: "industrial_zone.jpg",
    image:
      "https://images.unsplash.com/photo-1513828583688-c52646db42da?auto=format&fit=crop&w=900&q=80",
    type: "single",
    status: "completed",
    time: "2024-11-28 15:30",
    count: 1,
    targets: 5,
    detectedTargets: ["油罐", "烟囱", "建筑物"],
  },
]);

const filteredRecords = computed(() => {
  return historyRecords.value.filter((record) => {
    const keyword = searchQuery.value.trim().toLowerCase();
    const matchesSearch =
      !keyword || record.filename.toLowerCase().includes(keyword);
    const matchesStatus =
      !filterStatus.value || record.status === filterStatus.value;
    const matchesType = !filterType.value || record.type === filterType.value;
    return matchesSearch && matchesStatus && matchesType;
  });
});

const totalRecords = computed(() => filteredRecords.value.length);
const totalPages = computed(() => Math.max(1, Math.ceil(totalRecords.value / pageSize.value)));

const pagedRecords = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value;
  return filteredRecords.value.slice(start, start + pageSize.value);
});

const completedCount = computed(
  () => historyRecords.value.filter((item) => item.status === "completed").length,
);

const totalDetectedTargets = computed(() =>
  historyRecords.value.reduce((sum, item) => sum + item.targets, 0),
);

watch([searchQuery, filterStatus, filterType], () => {
  currentPage.value = 1;
});

const getStatusIcon = (status) => {
  const icons = {
    completed: CircleCheck,
    processing: Loading,
    failed: CircleClose,
  };
  return icons[status] || CircleCheck;
};

const getStatusText = (status) => {
  const texts = {
    completed: "检测完成",
    processing: "检测中",
    failed: "失败",
  };
  return texts[status] || status;
};

const getTypeText = (type) => {
  const texts = {
    single: "单图检测",
    batch: "批量检测",
    folder: "文件夹检测",
    video: "视频检测",
  };
  return texts[type] || type;
};

const viewRecord = (record) => {
  ElMessage.info(`记录「${record.filename}」的详情页可在下一阶段接入。`);
};

const downloadRecord = (record) => {
  ElMessage.success(`已开始准备导出「${record.filename}」的检测结果。`);
};

const deleteRecord = async (record) => {
  try {
    await ElMessageBox.confirm(`确定删除记录「${record.filename}」吗？`, "删除确认", {
      type: "warning",
    });
    historyRecords.value = historyRecords.value.filter((item) => item.id !== record.id);
    ElMessage.success("记录已删除");
  } catch (error) {
    return error;
  }
};

const resetFilters = () => {
  searchQuery.value = "";
  filterStatus.value = "";
  filterType.value = "";
};

const goToDetection = () => {
  router.push("/detection");
};

const handlePageChange = (page) => {
  currentPage.value = page;
};
</script>

<style scoped>
.history-page {
  padding: 4px 0 20px;
}

.overview-card,
.toolbar-card,
.pagination-card {
  padding: 24px 26px;
}

.overview-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
}

.overview-metrics {
  display: grid;
  grid-template-columns: repeat(3, minmax(120px, 1fr));
  gap: 14px;
  min-width: 420px;
}

.overview-item {
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 110px;
  padding: 18px 20px;
  border-radius: 20px;
  background: var(--surface-soft);
}

.overview-value {
  font-size: 28px;
  font-weight: 800;
  color: var(--text-primary);
}

.overview-label {
  margin-top: 8px;
  font-size: 13px;
  color: var(--text-secondary);
}

.toolbar-row {
  display: flex;
  gap: 14px;
  flex-wrap: wrap;
}

.search-input {
  flex: 1;
  min-width: 260px;
}

.filter-select {
  width: 170px;
}

.history-list {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.history-card {
  display: grid;
  grid-template-columns: 220px minmax(0, 1fr) auto;
  gap: 20px;
  padding: 20px;
  align-items: center;
}

.record-preview {
  position: relative;
  height: 148px;
  border-radius: 22px;
  overflow: hidden;
  background: var(--surface-soft);
}

.preview-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.status-badge {
  position: absolute;
  left: 14px;
  bottom: 14px;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 34px;
  padding: 0 12px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 700;
  color: #fff;
  backdrop-filter: blur(10px);
}

.status-badge.completed {
  background: rgba(98, 186, 77, 0.92);
}

.status-badge.processing {
  background: rgba(64, 158, 255, 0.92);
}

.status-badge.failed {
  background: rgba(245, 108, 108, 0.92);
}

.record-body {
  min-width: 0;
}

.record-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
}

.record-title-group {
  min-width: 0;
}

.record-filename {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-primary);
  word-break: break-word;
}

.record-type {
  display: inline-flex;
  margin-top: 10px;
  padding: 5px 10px;
  border-radius: 999px;
  background: var(--surface-soft);
  color: var(--text-secondary);
  font-size: 12px;
  font-weight: 600;
}

.record-time {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: var(--text-secondary);
  font-size: 13px;
  white-space: nowrap;
}

.record-stats {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  margin-top: 16px;
}

.stat-chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 36px;
  padding: 0 12px;
  border-radius: 999px;
  background: var(--surface-soft);
  color: var(--text-secondary);
  font-size: 13px;
  font-weight: 600;
}

.record-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 16px;
}

.detected-tag,
.empty-tag {
  display: inline-flex;
  align-items: center;
  min-height: 32px;
  padding: 0 12px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 600;
}

.detected-tag {
  background: var(--primary-light);
  color: var(--primary-dark);
}

.empty-tag {
  background: #f4f7f5;
  color: var(--text-secondary);
}

.record-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.empty-card {
  padding: 26px;
}

.empty-state {
  min-height: 320px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
}

.empty-icon {
  color: var(--text-placeholder);
  margin-bottom: 16px;
}

.empty-title {
  font-size: 20px;
  font-weight: 700;
  color: var(--text-primary);
}

.empty-desc {
  margin: 10px 0 22px;
  max-width: 320px;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.7;
}

.pagination-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.pagination-info {
  color: var(--text-secondary);
  font-size: 14px;
}

@media (max-width: 1280px) {
  .overview-card,
  .pagination-card {
    flex-direction: column;
    align-items: stretch;
  }

  .overview-metrics {
    min-width: 0;
  }

  .history-card {
    grid-template-columns: 1fr;
  }

  .record-actions {
    flex-direction: row;
    flex-wrap: wrap;
  }
}

@media (max-width: 860px) {
  .overview-metrics {
    grid-template-columns: 1fr;
  }

  .toolbar-row,
  .record-header,
  .pagination-card {
    flex-direction: column;
    align-items: stretch;
  }

  .filter-select {
    width: 100%;
  }
}
</style>
