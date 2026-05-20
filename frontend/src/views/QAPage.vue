<template>
  <div class="qa-page page-shell">
    <section class="intro-card rs-card">
      <div class="page-header-block">
        <h1 class="page-title">AI 智能问答</h1>
        <p class="page-subtitle">
          面向遥感目标检测场景的智能助手，可用于解释检测结果、分析目标类别、提供模型使用建议。
        </p>
      </div>

      <div class="intro-metrics">
        <div class="intro-item">
          <span class="intro-value">24h</span>
          <span class="intro-label">在线问答支持</span>
        </div>
        <div class="intro-item">
          <span class="intro-value">RSOD</span>
          <span class="intro-label">领域知识增强</span>
        </div>
        <div class="intro-item">
          <span class="intro-value">3+</span>
          <span class="intro-label">常见咨询场景</span>
        </div>
      </div>
    </section>

    <section class="qa-grid">
      <aside class="capability-card rs-card">
        <div class="panel-title">助手能力</div>
        <div class="capability-list">
          <div class="capability-item">
            <el-icon><DataAnalysis /></el-icon>
            <div>
              <div class="capability-title">检测结果解读</div>
              <div class="capability-desc">解释检测数量、目标类别与推理耗时等信息。</div>
            </div>
          </div>
          <div class="capability-item">
            <el-icon><CollectionTag /></el-icon>
            <div>
              <div class="capability-title">目标类别说明</div>
              <div class="capability-desc">帮助理解飞机、油罐、操场、船舶等目标特征。</div>
            </div>
          </div>
          <div class="capability-item">
            <el-icon><Opportunity /></el-icon>
            <div>
              <div class="capability-title">模型使用建议</div>
              <div class="capability-desc">根据影像内容给出上传、检测与复核建议。</div>
            </div>
          </div>
        </div>

        <div class="quick-question-block">
          <div class="block-title">快捷提问</div>
          <div class="quick-question-list">
            <button
              v-for="item in quickQuestions"
              :key="item"
              class="quick-question"
              @click="useQuickQuestion(item)"
            >
              {{ item }}
            </button>
          </div>
        </div>
      </aside>

      <section class="chat-card rs-card">
        <div class="chat-header">
          <div>
            <div class="panel-title">对话窗口</div>
            <div class="panel-subtitle">当前为前端模拟问答，Day3 可替换为真实 AI 接口</div>
          </div>
          <div class="assistant-badge">
            <el-icon><ChatDotRound /></el-icon>
            AI 助手在线
          </div>
        </div>

        <div class="chat-messages">
          <div
            v-for="message in messages"
            :key="message.id"
            class="message-row"
            :class="{ 'is-user': message.role === 'user' }"
          >
            <div class="message-avatar">
              <el-icon v-if="message.role === 'assistant'"><ChatDotRound /></el-icon>
              <el-icon v-else><User /></el-icon>
            </div>
            <div class="message-bubble">
              <div class="message-role">
                {{ message.role === "assistant" ? "AI 助手" : "我" }}
              </div>
              <div class="message-content">{{ message.content }}</div>
            </div>
          </div>

          <div v-if="sending" class="message-row">
            <div class="message-avatar">
              <el-icon><ChatDotRound /></el-icon>
            </div>
            <div class="message-bubble loading-bubble">
              <div class="message-role">AI 助手</div>
              <div class="message-content">正在整理分析建议，请稍候...</div>
            </div>
          </div>
        </div>

        <div class="chat-input-area">
          <el-input
            v-model="question"
            type="textarea"
            :rows="4"
            resize="none"
            maxlength="300"
            show-word-limit
            placeholder="请输入你关于遥感目标检测的问题，例如：如何理解检测结果中的置信度？"
            @keydown.ctrl.enter.prevent="sendQuestion"
          />
          <div class="chat-action-row">
            <div class="input-tip">按 Ctrl + Enter 可快速发送</div>
            <el-button type="primary" :loading="sending" @click="sendQuestion">
              <el-icon><Position /></el-icon>
              发送问题
            </el-button>
          </div>
        </div>
      </section>
    </section>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { ElMessage } from "element-plus";
import {
  ChatDotRound,
  CollectionTag,
  DataAnalysis,
  Opportunity,
  Position,
  User,
} from "@element-plus/icons-vue";

const question = ref("");
const sending = ref(false);
const messageId = ref(2);

const quickQuestions = [
  "如何理解检测结果中的置信度？",
  "如果没有识别到目标，我该怎么处理？",
  "单图检测适合哪些使用场景？",
];

const messages = ref([
  {
    id: 1,
    role: "assistant",
    content:
      "你好，我是遥感目标检测 AI 助手。我可以帮助你理解检测结果、解释目标类别，并提供模型使用建议。",
  },
]);

const buildAnswer = (text) => {
  if (text.includes("置信度")) {
    return "置信度表示模型对当前目标判断的把握程度，数值越高通常说明识别越可靠。建议结合目标框位置和原图内容综合判断，不要只看单一分值。";
  }

  if (text.includes("没有识别到") || text.includes("未识别")) {
    return "如果没有识别到目标，建议先检查影像分辨率、目标尺度和拍摄区域，其次可尝试更换模型版本，最后结合原图人工复核是否存在漏检情况。";
  }

  if (text.includes("单图检测")) {
    return "单图检测适用于快速验证单张遥感影像中的目标情况，常见于样例演示、数据抽检、任务预判和模型效果快速确认等场景。";
  }

  return "已收到你的问题。基于当前平台能力，建议结合检测结果页中的目标数量、类别清单和可视化结果进行综合分析；后续接入真实 AI 服务后可提供更深入的专业解释。";
};

const useQuickQuestion = (item) => {
  question.value = item;
  sendQuestion();
};

const sendQuestion = async () => {
  const content = question.value.trim();
  if (!content) {
    ElMessage.warning("请输入问题内容");
    return;
  }

  messages.value.push({
    id: messageId.value++,
    role: "user",
    content,
  });

  question.value = "";
  sending.value = true;

  setTimeout(() => {
    messages.value.push({
      id: messageId.value++,
      role: "assistant",
      content: buildAnswer(content),
    });
    sending.value = false;
  }, 700);
};
</script>

<style scoped>
.qa-page {
  padding: 4px 0 20px;
}

.intro-card {
  display: flex;
  justify-content: space-between;
  gap: 24px;
  padding: 26px 28px;
}

.intro-metrics {
  display: grid;
  grid-template-columns: repeat(3, minmax(110px, 1fr));
  gap: 14px;
  min-width: 360px;
}

.intro-item {
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 108px;
  padding: 18px 20px;
  border-radius: 20px;
  background: var(--surface-soft);
}

.intro-value {
  font-size: 26px;
  font-weight: 800;
  color: var(--text-primary);
}

.intro-label {
  margin-top: 8px;
  font-size: 13px;
  color: var(--text-secondary);
}

.qa-grid {
  display: grid;
  grid-template-columns: minmax(280px, 360px) minmax(0, 1fr);
  gap: 20px;
  align-items: start;
}

.capability-card,
.chat-card {
  padding: 24px;
}

.capability-list {
  display: flex;
  flex-direction: column;
  gap: 14px;
  margin-top: 18px;
}

.capability-item {
  display: flex;
  gap: 12px;
  padding: 16px;
  border-radius: 18px;
  background: var(--surface-soft);
  color: var(--text-secondary);
}

.capability-item .el-icon {
  margin-top: 2px;
  color: var(--primary-color);
  font-size: 18px;
}

.capability-title {
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
}

.capability-desc {
  margin-top: 6px;
  line-height: 1.6;
  font-size: 13px;
}

.quick-question-block {
  margin-top: 22px;
}

.block-title,
.panel-title {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-primary);
}

.quick-question-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 14px;
}

.quick-question {
  border: 1px solid var(--border-color);
  background: #fff;
  border-radius: 16px;
  padding: 12px 14px;
  text-align: left;
  color: var(--text-secondary);
  font-size: 13px;
  cursor: pointer;
  transition:
    border-color 0.2s ease,
    transform 0.2s ease;
}

.quick-question:hover {
  border-color: rgba(47, 190, 106, 0.25);
  transform: translateY(-1px);
}

.chat-header {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  align-items: flex-start;
  padding-bottom: 18px;
  border-bottom: 1px solid var(--border-light);
}

.panel-subtitle {
  margin-top: 6px;
  font-size: 13px;
  color: var(--text-secondary);
}

.assistant-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 38px;
  padding: 0 14px;
  border-radius: 999px;
  background: var(--primary-light);
  color: var(--primary-dark);
  font-size: 13px;
  font-weight: 700;
  white-space: nowrap;
}

.chat-messages {
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 420px;
  max-height: 520px;
  overflow-y: auto;
  padding: 22px 4px 10px 0;
}

.message-row {
  display: flex;
  gap: 12px;
  align-items: flex-start;
}

.message-row.is-user {
  flex-direction: row-reverse;
}

.message-avatar {
  width: 42px;
  height: 42px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--surface-soft);
  color: var(--primary-color);
  flex-shrink: 0;
}

.message-row.is-user .message-avatar {
  background: rgba(64, 158, 255, 0.12);
  color: #409eff;
}

.message-bubble {
  max-width: min(78%, 720px);
  padding: 14px 16px;
  border-radius: 18px;
  background: var(--surface-soft);
  color: var(--text-secondary);
}

.message-row.is-user .message-bubble {
  background: var(--primary-light);
  color: var(--primary-dark);
}

.loading-bubble {
  opacity: 0.9;
}

.message-role {
  font-size: 12px;
  font-weight: 700;
  margin-bottom: 8px;
  color: var(--text-secondary);
}

.message-row.is-user .message-role {
  color: rgba(18, 52, 32, 0.7);
}

.message-content {
  font-size: 14px;
  line-height: 1.8;
  white-space: pre-wrap;
}

.chat-input-area {
  padding-top: 18px;
  border-top: 1px solid var(--border-light);
}

.chat-action-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin-top: 14px;
}

.input-tip {
  font-size: 12px;
  color: var(--text-placeholder);
}

@media (max-width: 1280px) {
  .intro-card {
    flex-direction: column;
  }

  .qa-grid {
    grid-template-columns: 1fr;
  }

  .intro-metrics {
    min-width: 0;
  }
}

@media (max-width: 860px) {
  .intro-metrics {
    grid-template-columns: 1fr;
  }

  .chat-header,
  .chat-action-row {
    flex-direction: column;
    align-items: stretch;
  }

  .message-bubble {
    max-width: 100%;
  }
}
</style>
