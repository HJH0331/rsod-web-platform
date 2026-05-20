<template>
  <div class="detection-page page-shell">
    <section class="hero-card rs-card">
      <div class="hero-copy">
        <div class="hero-badge">智能检测工作台</div>
        <h1 class="page-title">上传遥感影像，立即识别多类目标</h1>
        <p class="page-subtitle">
          支持飞机、油罐、操场、建筑物、船舶与农业虫害等目标检测，实时展示识别结果、目标清单与诊断建议。
        </p>
      </div>

      <div class="hero-metrics">
        <div class="metric-item">
          <span class="metric-value">6+</span>
          <span class="metric-label">支持识别类别</span>
        </div>
        <div class="metric-item">
          <span class="metric-value">YOLO</span>
          <span class="metric-label">推理引擎</span>
        </div>
        <div class="metric-item">
          <span class="metric-value">24h</span>
          <span class="metric-label">服务可用</span>
        </div>
      </div>
    </section>

    <section class="upload-mode-grid">
      <div
        v-for="tab in functionTabs"
        :key="tab.key"
        class="upload-mode-card rs-panel"
        :class="{ active: activeTab === tab.key }"
        :data-key="tab.key"
        @click="handleTabClick(tab.key)"
      >
        <input
          class="file-input"
          type="file"
          :accept="tab.accept"
          :multiple="tab.multiple"
          @change="handleFileChange($event, tab.key)"
          @click.stop
        />
        <div class="upload-mode-icon">
          <el-icon :size="20"><component :is="tab.icon" /></el-icon>
        </div>
        <div class="upload-mode-info">
          <div class="upload-mode-title">{{ tab.name }}</div>
          <div class="upload-mode-desc">{{ tab.desc }}</div>
        </div>
        <div class="upload-mode-state">
          {{ tab.key === "single" ? "可用" : "规划中" }}
        </div>
      </div>
    </section>

    <section class="control-bar rs-card">
      <div class="control-left">
        <div class="control-block">
          <span class="control-label">当前模型</span>
          <el-select v-model="selectedModel" class="model-select">
            <el-option label="pest-v1" value="pest-v1" />
            <el-option label="pest-v2" value="pest-v2" />
          </el-select>
        </div>

        <div class="control-block">
          <span class="control-label">检测状态</span>
          <div v-if="isDetecting" class="status-pill status-warning">检测中</div>
          <div v-else-if="detectionResult" class="status-pill status-success">检测完成</div>
          <div v-else class="status-pill status-idle">等待上传</div>
        </div>
      </div>

      <div class="control-right">
        <el-button @click="triggerSingleUpload">
          <el-icon><UploadFilled /></el-icon>
          选择图片
        </el-button>
        <el-button type="primary" :disabled="!lastSelectedFile" @click="redetectCurrentFile">
          <el-icon><Refresh /></el-icon>
          重新检测
        </el-button>
      </div>
    </section>

    <section class="workspace-grid">
      <div class="preview-panel rs-card">
        <div class="panel-head">
          <div>
            <div class="panel-title">检测预览</div>
            <div class="panel-subtitle">原图与检测结果可视化对比</div>
          </div>

          <div class="compare-actions">
            <el-button
              size="small"
              :type="compareMode === 'side' ? 'primary' : 'default'"
              @click="compareMode = 'side'"
            >
              <el-icon><Operation /></el-icon>
              并排对比
            </el-button>
            <el-button
              size="small"
              :type="compareMode === 'stack' ? 'primary' : 'default'"
              @click="compareMode = 'stack'"
            >
              <el-icon><Grid /></el-icon>
              上下对比
            </el-button>
          </div>
        </div>

        <div class="preview-canvas" :class="compareMode">
          <div class="image-card">
            <div class="image-card-top">
              <span>原始图片</span>
              <span v-if="selectedFileName" class="image-meta">{{ selectedFileName }}</span>
            </div>
            <div class="image-frame">
              <img v-if="originalImage" :src="originalImage" alt="原始图片" class="compare-image" />
              <div v-else class="image-placeholder">
                <el-icon :size="28"><Picture /></el-icon>
                <span>点击上方“单图检测”或“选择图片”上传待检测影像</span>
              </div>
            </div>
          </div>

          <div class="image-card">
            <div class="image-card-top">
              <span>检测结果</span>
              <span v-if="detectionResult" class="image-meta">
                {{ detectionResult.total_objects }} 个目标
              </span>
            </div>
            <div class="image-frame result-frame">
              <img v-if="resultImage" :src="resultImage" alt="检测结果" class="compare-image" />
              <div v-else-if="isDetecting" class="image-placeholder">
                <el-icon class="rotating" :size="28"><Loading /></el-icon>
                <span>模型正在推理，请稍候...</span>
              </div>
              <div v-else class="image-placeholder">
                <el-icon :size="28"><DataBoard /></el-icon>
                <span>检测完成后将在此展示结果图</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="info-column">
        <div class="summary-card rs-card">
          <div class="panel-title">检测摘要</div>
          <div class="summary-grid">
            <div class="summary-item">
              <span class="summary-label">检测模型</span>
              <span class="summary-value">{{ selectedModel }}</span>
            </div>
            <div class="summary-item">
              <span class="summary-label">目标数量</span>
              <span class="summary-value">{{ detectionResult?.total_objects ?? "--" }}</span>
            </div>
            <div class="summary-item">
              <span class="summary-label">推理耗时</span>
              <span class="summary-value">
                {{ detectionResult ? `${detectionResult.detection_time}s` : "--" }}
              </span>
            </div>
            <div class="summary-item">
              <span class="summary-label">结果编号</span>
              <span class="summary-value summary-id">
                {{ detectionResult?.detection_id?.slice(0, 8) ?? "--" }}
              </span>
            </div>
          </div>
        </div>

        <div class="list-card rs-card">
          <div class="panel-head compact">
            <div>
              <div class="panel-title">识别清单</div>
              <div class="panel-subtitle">展示所有检测到的目标与置信度</div>
            </div>
          </div>

          <div v-if="!detectionResult || detectionResult.total_objects === 0" class="empty-state">
            <el-icon class="empty-icon"><CircleCheck /></el-icon>
            <div class="empty-title">暂无识别结果</div>
            <div class="empty-desc">上传图片后将在此列出目标类别、置信度和统计信息</div>
          </div>

          <div v-else class="detection-list">
            <div
              v-for="(box, index) in detectionResult.boxes"
              :key="`${box.class_name}-${index}`"
              class="detection-item"
            >
              <div class="detection-copy">
                <div class="detection-name">{{ box.class_name }}</div>
                <div class="detection-desc">
                  坐标：{{ formatBox(box) }}
                </div>
              </div>
              <div class="confidence-pill">{{ (box.confidence * 100).toFixed(1) }}%</div>
            </div>
          </div>
        </div>

        <div class="advice-card rs-card">
          <div class="panel-title">AI 诊断建议</div>
          <div class="advice-content">
            <p v-if="isDetecting">
              当前影像正在执行目标检测，系统会在推理完成后自动更新目标清单与结果预览。
            </p>
            <p v-else-if="!detectionResult">
              暂未开始检测。建议上传清晰的遥感影像，并选择合适的模型版本以获得更稳定的识别效果。
            </p>
            <p v-else-if="detectionResult.total_objects === 0">
              当前影像未识别到目标。建议检查图像分辨率、拍摄区域或切换模型版本后重新检测。
            </p>
            <p v-else>
              本次共检测到 {{ detectionResult.total_objects }} 个目标，推理耗时
              {{ detectionResult.detection_time }}s，使用模型 {{ detectionResult.model_name }}。
              建议结合结果图进一步核验重点区域，并可进入历史记录页统一追踪检测任务。
            </p>
          </div>

          <div class="action-row">
            <el-button @click="triggerSingleUpload">
              <el-icon><UploadFilled /></el-icon>
              上传新影像
            </el-button>
            <el-button type="primary">
              <el-icon><Document /></el-icon>
              查看完整报告
            </el-button>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { ElLoading, ElMessage } from "element-plus";
import {
  CircleCheck,
  DataBoard,
  Document,
  Folder,
  Grid,
  Loading,
  Monitor,
  Operation,
  Picture,
  Plus,
  Refresh,
  UploadFilled,
} from "@element-plus/icons-vue";
import { detectSingleImage } from "../api/detection";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api";
const STATIC_BASE_URL = API_BASE_URL.replace(/\/api\/?$/, "");

const normalizeImageUrl = (url) => {
  if (!url) {
    return "";
  }

  if (
    url.startsWith("http://") ||
    url.startsWith("https://") ||
    url.startsWith("blob:") ||
    url.startsWith("data:")
  ) {
    return url;
  }

  if (url.startsWith("/")) {
    return `${STATIC_BASE_URL}${url}`;
  }

  return `${STATIC_BASE_URL}/${url}`;
};

const selectedModel = ref("pest-v1");
const activeTab = ref("single");
const compareMode = ref("side");
const originalImage = ref("");
const resultImage = ref("");
const detectionResult = ref(null);
const isDetecting = ref(false);
const selectedFileName = ref("");
const lastSelectedFile = ref(null);

const functionTabs = [
  {
    key: "single",
    name: "单图检测",
    desc: "快速识别一张图片并返回检测结果",
    icon: Picture,
    accept: "image/*",
    multiple: false,
  },
  {
    key: "batch",
    name: "批量检测",
    desc: "多图任务批量处理能力，后续接入",
    icon: Plus,
    accept: "image/*",
    multiple: true,
  },
  {
    key: "folder",
    name: "文件夹检测",
    desc: "按文件夹上传整组影像，后续接入",
    icon: Folder,
    accept: "image/*",
    multiple: true,
  },
  {
    key: "video",
    name: "视频检测",
    desc: "面向视频流的自动分析能力，后续接入",
    icon: Monitor,
    accept: "video/*",
    multiple: false,
  },
];

const triggerSingleUpload = () => {
  activeTab.value = "single";
  const input = document.querySelector(`.upload-mode-card[data-key="single"] .file-input`);
  if (input) {
    input.click();
  }
};

const handleTabClick = (key) => {
  activeTab.value = key;
  if (key !== "single") {
    ElMessage.info("当前阶段仅开放单图检测，其他模式将在后续版本接入。");
  }
  const input = document.querySelector(`.upload-mode-card[data-key="${key}"] .file-input`);
  if (input) {
    input.click();
  }
};

const handleFileChange = async (event, tabKey) => {
  event.stopPropagation();
  event.preventDefault();
  const files = event.target.files;

  if (files && files.length > 0) {
    if (tabKey === "single") {
      await performSingleDetection(files[0]);
    } else {
      ElMessage.info("当前仅支持单图检测。");
    }
  }

  setTimeout(() => {
    event.target.value = "";
  }, 0);
};

const performSingleDetection = async (file) => {
  const loading = ElLoading.service({
    lock: true,
    text: "正在执行检测，请稍候...",
    background: "rgba(15, 23, 42, 0.35)",
  });

  try {
    isDetecting.value = true;
    lastSelectedFile.value = file;
    selectedFileName.value = file.name;
    originalImage.value = URL.createObjectURL(file);
    resultImage.value = "";
    detectionResult.value = null;

    const formData = new FormData();
    formData.append("file", file);
    formData.append("model_name", selectedModel.value);

    const response = await detectSingleImage(formData);
    if (response.success && response.data) {
      detectionResult.value = response.data;
      resultImage.value = normalizeImageUrl(response.data.result_image_url);
      ElMessage.success("检测成功");
      return;
    }

    ElMessage.error(response.message || "检测失败");
  } catch (error) {
    console.error("检测错误:", error);
    ElMessage.error("检测失败，请稍后重试");
  } finally {
    isDetecting.value = false;
    loading.close();
  }
};

const redetectCurrentFile = async () => {
  if (!lastSelectedFile.value) {
    ElMessage.warning("请先选择一张图片");
    return;
  }
  await performSingleDetection(lastSelectedFile.value);
};

const formatBox = (box) => {
  return `${Math.round(box.x1)}, ${Math.round(box.y1)} · ${Math.round(box.x2)}, ${Math.round(box.y2)}`;
};
</script>

<style scoped>
.detection-page {
  padding: 4px 0 20px;
}

.hero-card {
  display: flex;
  justify-content: space-between;
  gap: 24px;
  padding: 28px 30px;
  background:
    radial-gradient(circle at left top, rgba(47, 190, 106, 0.14), transparent 34%),
    linear-gradient(135deg, #ffffff 0%, #f8fcf9 100%);
}

.hero-copy {
  max-width: 780px;
}

.hero-badge {
  display: inline-flex;
  align-items: center;
  min-height: 32px;
  padding: 0 14px;
  border-radius: 999px;
  background: var(--primary-light);
  color: var(--primary-dark);
  font-size: 13px;
  font-weight: 700;
  margin-bottom: 14px;
}

.hero-metrics {
  display: grid;
  grid-template-columns: repeat(3, minmax(110px, 1fr));
  gap: 14px;
  min-width: 360px;
}

.metric-item {
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 110px;
  padding: 20px 18px;
  border-radius: 22px;
  background: rgba(255, 255, 255, 0.88);
  border: 1px solid rgba(231, 239, 233, 0.95);
}

.metric-value {
  font-size: 26px;
  font-weight: 800;
  color: var(--text-primary);
}

.metric-label {
  margin-top: 8px;
  font-size: 13px;
  color: var(--text-secondary);
}

.upload-mode-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
}

.upload-mode-card {
  position: relative;
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 20px 18px;
  cursor: pointer;
  overflow: hidden;
  transition:
    transform 0.2s ease,
    border-color 0.2s ease,
    box-shadow 0.2s ease;
}

.upload-mode-card:hover {
  transform: translateY(-2px);
  border-color: rgba(47, 190, 106, 0.22);
}

.upload-mode-card.active {
  border-color: rgba(47, 190, 106, 0.26);
  box-shadow: 0 14px 28px rgba(47, 190, 106, 0.08);
}

.file-input {
  position: absolute;
  inset: 0;
  opacity: 0;
  cursor: pointer;
}

.upload-mode-icon {
  width: 50px;
  height: 50px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--surface-soft);
  color: var(--primary-color);
  flex-shrink: 0;
}

.upload-mode-info {
  min-width: 0;
  flex: 1;
}

.upload-mode-title {
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
}

.upload-mode-desc {
  margin-top: 6px;
  font-size: 12px;
  line-height: 1.5;
  color: var(--text-secondary);
}

.upload-mode-state {
  align-self: flex-start;
  padding: 4px 10px;
  border-radius: 999px;
  background: #f4f7f5;
  color: var(--text-secondary);
  font-size: 12px;
  font-weight: 600;
}

.control-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  padding: 20px 24px;
}

.control-left,
.control-right {
  display: flex;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
}

.control-block {
  display: flex;
  align-items: center;
  gap: 12px;
}

.control-label {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-secondary);
}

.model-select {
  width: 180px;
}

.status-pill {
  display: inline-flex;
  align-items: center;
  min-height: 36px;
  padding: 0 14px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 700;
}

.status-success {
  background: var(--success-bg);
  color: var(--success-text);
}

.status-warning {
  background: rgba(255, 182, 72, 0.14);
  color: #d48806;
}

.status-idle {
  background: #f4f7f5;
  color: var(--text-secondary);
}

.workspace-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.7fr) minmax(340px, 0.95fr);
  gap: 22px;
  align-items: start;
}

.preview-panel,
.summary-card,
.list-card,
.advice-card {
  padding: 24px;
}

.panel-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 16px;
  margin-bottom: 20px;
}

.panel-head.compact {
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

.compare-actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.preview-canvas {
  display: grid;
  gap: 18px;
}

.preview-canvas.side {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.preview-canvas.stack {
  grid-template-columns: 1fr;
}

.image-card {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.image-card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  font-size: 14px;
  font-weight: 700;
  color: var(--text-primary);
}

.image-meta {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-secondary);
}

.image-frame {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 360px;
  border-radius: 24px;
  background:
    linear-gradient(180deg, rgba(247, 250, 248, 0.95), rgba(255, 255, 255, 1));
  border: 1px dashed var(--border-strong);
  overflow: hidden;
}

.result-frame {
  border-style: solid;
}

.compare-image {
  width: 100%;
  height: 100%;
  object-fit: contain;
  background: #eef3f0;
}

.image-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  max-width: 280px;
  text-align: center;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.6;
}

.rotating {
  animation: spin 1s linear infinite;
}

.info-column {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.summary-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
  margin-top: 18px;
}

.summary-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 16px;
  border-radius: 18px;
  background: var(--surface-soft);
}

.summary-label {
  font-size: 12px;
  color: var(--text-secondary);
}

.summary-value {
  font-size: 16px;
  font-weight: 700;
  color: var(--text-primary);
}

.summary-id {
  word-break: break-all;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 220px;
  text-align: center;
  color: var(--text-secondary);
}

.empty-icon {
  font-size: 34px;
  color: var(--primary-color);
  margin-bottom: 12px;
}

.empty-title {
  font-size: 16px;
  font-weight: 700;
  color: var(--text-primary);
}

.empty-desc {
  margin-top: 8px;
  max-width: 260px;
  font-size: 13px;
  line-height: 1.7;
}

.detection-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.detection-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  padding: 14px 16px;
  border-radius: 18px;
  background: var(--surface-soft);
}

.detection-copy {
  min-width: 0;
}

.detection-name {
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
}

.detection-desc {
  margin-top: 6px;
  font-size: 12px;
  line-height: 1.5;
  color: var(--text-secondary);
}

.confidence-pill {
  flex-shrink: 0;
  padding: 7px 12px;
  border-radius: 999px;
  background: var(--primary-light);
  color: var(--primary-dark);
  font-size: 13px;
  font-weight: 700;
}

.advice-content {
  margin-top: 14px;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.8;
}

.advice-content p {
  margin: 0;
}

.action-row {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  margin-top: 20px;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }

  to {
    transform: rotate(360deg);
  }
}

@media (max-width: 1280px) {
  .hero-card,
  .control-bar {
    padding: 22px;
  }

  .upload-mode-grid,
  .preview-canvas.side,
  .summary-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .workspace-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 860px) {
  .hero-card {
    flex-direction: column;
  }

  .hero-metrics,
  .upload-mode-grid,
  .preview-canvas.side,
  .summary-grid {
    grid-template-columns: 1fr;
    min-width: 0;
  }

  .panel-head,
  .control-bar {
    flex-direction: column;
    align-items: stretch;
  }

  .control-right {
    justify-content: stretch;
  }

  .control-right :deep(.el-button) {
    flex: 1;
  }

  .image-frame {
    min-height: 280px;
  }
}
</style>
