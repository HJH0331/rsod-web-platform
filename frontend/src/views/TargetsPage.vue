<template>
  <div class="targets-page page-shell">
    <section class="overview-card rs-card">
      <div class="page-header-block">
        <h1 class="page-title">目标检测库</h1>
        <p class="page-subtitle">
          汇总平台当前支持识别的遥感目标类别，便于快速了解模型能力范围与各类目标说明。
        </p>
      </div>

      <div class="overview-metrics">
        <div class="metric-item">
          <span class="metric-value">{{ totalTargets }}</span>
          <span class="metric-label">目标总数</span>
        </div>
        <div class="metric-item">
          <span class="metric-value">{{ categories.length }}</span>
          <span class="metric-label">类别数量</span>
        </div>
        <div class="metric-item">
          <span class="metric-value">{{ filteredTargetCount }}</span>
          <span class="metric-label">当前匹配结果</span>
        </div>
      </div>
    </section>

    <section class="toolbar-card rs-card">
      <div class="toolbar-row">
        <el-input
          v-model="searchQuery"
          placeholder="搜索目标类别或名称，例如：飞机、油罐、港口"
          class="search-input"
        >
          <template #prefix>
            <el-icon><Search /></el-icon>
          </template>
        </el-input>

        <el-button @click="resetSearch">
          <el-icon><RefreshLeft /></el-icon>
          重置搜索
        </el-button>
      </div>
    </section>

    <section v-if="filteredCategories.length" class="categories-grid">
      <article
        v-for="category in filteredCategories"
        :key="category.id"
        class="category-card rs-card"
      >
        <div class="category-header">
          <div class="category-icon" :style="{ backgroundColor: category.color }">
            <el-icon :size="24"><component :is="category.icon" /></el-icon>
          </div>
          <div class="category-info">
            <div class="category-name">{{ category.name }}</div>
            <div class="category-count">{{ category.targets.length }} 个目标</div>
          </div>
        </div>

        <div class="target-list">
          <button
            v-for="target in category.targets"
            :key="target.id"
            class="target-item"
            @click="showTargetDetail(target)"
          >
            <span class="target-item-left">
              <el-icon><CircleCheck /></el-icon>
              <span>{{ target.name }}</span>
            </span>
            <span class="target-accuracy">{{ target.accuracy }}</span>
          </button>
        </div>
      </article>
    </section>

    <section v-else class="empty-card rs-card">
      <div class="empty-state">
        <el-icon :size="60" class="empty-icon"><HelpFilled /></el-icon>
        <div class="empty-title">未找到匹配的目标类别</div>
        <div class="empty-desc">可以尝试更换关键词，或清空搜索后查看全部目标库内容。</div>
        <el-button type="primary" @click="resetSearch">
          <el-icon><RefreshLeft /></el-icon>
          查看全部目标
        </el-button>
      </div>
    </section>

    <el-dialog
      v-if="selectedTarget"
      v-model="showDialog"
      :title="selectedTarget.name"
      width="460px"
      destroy-on-close
    >
      <div class="target-detail">
        <div
          class="detail-icon"
          :style="{ backgroundColor: getCategoryColor(selectedTarget.categoryId) }"
        >
          <el-icon :size="34"><component :is="getCategoryIcon(selectedTarget.categoryId)" /></el-icon>
        </div>

        <div class="detail-grid">
          <div class="detail-item">
            <span class="detail-label">所属类别</span>
            <span class="detail-value">{{ getCategoryName(selectedTarget.categoryId) }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">目标名称</span>
            <span class="detail-value">{{ selectedTarget.name }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">检测精度</span>
            <span class="detail-value">{{ selectedTarget.accuracy }}</span>
          </div>
          <div class="detail-item detail-full">
            <span class="detail-label">目标描述</span>
            <span class="detail-value">{{ selectedTarget.description }}</span>
          </div>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { computed, ref } from "vue";
import {
  Bicycle,
  CircleCheck,
  HelpFilled,
  OfficeBuilding,
  RefreshLeft,
  Search,
  Setting,
  Sunny,
} from "@element-plus/icons-vue";

const searchQuery = ref("");
const showDialog = ref(false);
const selectedTarget = ref(null);

const categories = ref([
  {
    id: 1,
    name: "交通工具类",
    icon: Bicycle,
    color: "#3b82f6",
    targets: [
      {
        id: 1,
        name: "飞机",
        categoryId: 1,
        description: "各类民航、军用飞机",
        accuracy: "98.5%",
      },
      {
        id: 2,
        name: "船舶",
        categoryId: 1,
        description: "货轮、客轮、军舰等",
        accuracy: "97.2%",
      },
      {
        id: 3,
        name: "汽车",
        categoryId: 1,
        description: "各类乘用车、商用车",
        accuracy: "96.8%",
      },
      {
        id: 4,
        name: "火车",
        categoryId: 1,
        description: "客运、货运列车",
        accuracy: "95.6%",
      },
      {
        id: 5,
        name: "卡车",
        categoryId: 1,
        description: "大型货运卡车",
        accuracy: "94.3%",
      },
    ],
  },
  {
    id: 2,
    name: "建筑设施类",
    icon: OfficeBuilding,
    color: "#10b981",
    targets: [
      {
        id: 6,
        name: "油罐",
        categoryId: 2,
        description: "储油罐、储气罐",
        accuracy: "99.1%",
      },
      {
        id: 7,
        name: "立交桥",
        categoryId: 2,
        description: "城市互通立交桥",
        accuracy: "97.8%",
      },
      {
        id: 8,
        name: "体育场",
        categoryId: 2,
        description: "各类体育场馆",
        accuracy: "96.4%",
      },
      {
        id: 9,
        name: "港口",
        categoryId: 2,
        description: "海港、河港设施",
        accuracy: "95.9%",
      },
      {
        id: 10,
        name: "机场跑道",
        categoryId: 2,
        description: "机场起降跑道",
        accuracy: "98.7%",
      },
    ],
  },
  {
    id: 3,
    name: "自然地貌类",
    icon: Sunny,
    color: "#f59e0b",
    targets: [
      {
        id: 11,
        name: "湖泊",
        categoryId: 3,
        description: "天然或人工湖泊",
        accuracy: "99.5%",
      },
      {
        id: 12,
        name: "河流",
        categoryId: 3,
        description: "江河溪流",
        accuracy: "98.9%",
      },
      {
        id: 13,
        name: "森林",
        categoryId: 3,
        description: "成片树林",
        accuracy: "97.6%",
      },
      {
        id: 14,
        name: "农田",
        categoryId: 3,
        description: "耕地、农田",
        accuracy: "96.2%",
      },
      {
        id: 15,
        name: "山地",
        categoryId: 3,
        description: "山脉、丘陵",
        accuracy: "95.4%",
      },
    ],
  },
  {
    id: 4,
    name: "其他目标",
    icon: Setting,
    color: "#8b5cf6",
    targets: [
      {
        id: 16,
        name: "风力发电机",
        categoryId: 4,
        description: "大型风力发电设施",
        accuracy: "98.3%",
      },
      {
        id: 17,
        name: "太阳能板",
        categoryId: 4,
        description: "光伏太阳能板",
        accuracy: "97.1%",
      },
      {
        id: 18,
        name: "桥梁",
        categoryId: 4,
        description: "公路、铁路桥梁",
        accuracy: "96.7%",
      },
      {
        id: 19,
        name: "烟囱",
        categoryId: 4,
        description: "工业烟囱",
        accuracy: "95.8%",
      },
      {
        id: 20,
        name: "储水池",
        categoryId: 4,
        description: "蓄水池、水库",
        accuracy: "94.9%",
      },
    ],
  },
]);

const filteredCategories = computed(() => {
  if (!searchQuery.value.trim()) {
    return categories.value;
  }

  const query = searchQuery.value.trim().toLowerCase();
  return categories.value
    .map((category) => ({
      ...category,
      targets: category.targets.filter((target) =>
        target.name.toLowerCase().includes(query),
      ),
    }))
    .filter(
      (category) =>
        category.name.toLowerCase().includes(query) || category.targets.length > 0,
    );
});

const totalTargets = computed(() =>
  categories.value.reduce((sum, category) => sum + category.targets.length, 0),
);

const filteredTargetCount = computed(() =>
  filteredCategories.value.reduce((sum, category) => sum + category.targets.length, 0),
);

const getCategoryColor = (categoryId) => {
  const category = categories.value.find((item) => item.id === categoryId);
  return category ? category.color : "#6b7280";
};

const getCategoryIcon = (categoryId) => {
  const category = categories.value.find((item) => item.id === categoryId);
  return category ? category.icon : Setting;
};

const getCategoryName = (categoryId) => {
  const category = categories.value.find((item) => item.id === categoryId);
  return category ? category.name : "未知类别";
};

const showTargetDetail = (target) => {
  selectedTarget.value = target;
  showDialog.value = true;
};

const resetSearch = () => {
  searchQuery.value = "";
};
</script>

<style scoped>
.targets-page {
  padding: 4px 0 20px;
}

.overview-card,
.toolbar-card,
.empty-card {
  padding: 24px 26px;
}

.overview-card {
  display: flex;
  justify-content: space-between;
  gap: 24px;
  align-items: center;
}

.overview-metrics {
  display: grid;
  grid-template-columns: repeat(3, minmax(120px, 1fr));
  gap: 14px;
  min-width: 420px;
}

.metric-item {
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 110px;
  padding: 18px 20px;
  border-radius: 20px;
  background: var(--surface-soft);
}

.metric-value {
  font-size: 28px;
  font-weight: 800;
  color: var(--text-primary);
}

.metric-label {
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
  min-width: 280px;
}

.categories-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}

.category-card {
  padding: 22px;
}

.category-header {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 18px;
}

.category-icon {
  width: 54px;
  height: 54px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  flex-shrink: 0;
}

.category-name {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-primary);
}

.category-count {
  margin-top: 6px;
  font-size: 13px;
  color: var(--text-secondary);
}

.target-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.target-item {
  width: 100%;
  border: 0;
  background: var(--surface-soft);
  border-radius: 18px;
  padding: 14px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  text-align: left;
  cursor: pointer;
  transition:
    transform 0.2s ease,
    box-shadow 0.2s ease;
}

.target-item:hover {
  transform: translateY(-1px);
  box-shadow: 0 12px 26px rgba(15, 23, 42, 0.05);
}

.target-item-left {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: var(--text-primary);
  font-size: 14px;
  font-weight: 600;
}

.target-item-left .el-icon {
  color: var(--primary-color);
}

.target-accuracy {
  flex-shrink: 0;
  padding: 6px 10px;
  border-radius: 999px;
  background: var(--primary-light);
  color: var(--primary-dark);
  font-size: 12px;
  font-weight: 700;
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
  max-width: 320px;
  margin: 10px 0 22px;
  font-size: 14px;
  line-height: 1.7;
  color: var(--text-secondary);
}

.target-detail {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 22px;
  padding: 8px 0 4px;
}

.detail-icon {
  width: 84px;
  height: 84px;
  border-radius: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
}

.detail-grid {
  width: 100%;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}

.detail-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 14px 16px;
  border-radius: 16px;
  background: var(--surface-soft);
}

.detail-full {
  grid-column: 1 / -1;
}

.detail-label {
  font-size: 12px;
  color: var(--text-secondary);
}

.detail-value {
  font-size: 14px;
  line-height: 1.7;
  font-weight: 600;
  color: var(--text-primary);
}

@media (max-width: 1280px) {
  .overview-card {
    flex-direction: column;
    align-items: stretch;
  }

  .overview-metrics {
    min-width: 0;
  }

  .categories-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 860px) {
  .overview-metrics,
  .detail-grid {
    grid-template-columns: 1fr;
  }

  .toolbar-row {
    flex-direction: column;
    align-items: stretch;
  }

  .search-input {
    min-width: 0;
  }

  .target-item {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>
