<template>
  <div class="main-layout">
    <aside class="sidebar-shell">
      <div class="sidebar-card">
        <slot name="sidebar"></slot>
      </div>
    </aside>

    <div class="main-shell">
      <header class="header-shell">
        <div class="header-card">
          <slot name="header"></slot>
        </div>
      </header>

      <main class="content-shell">
        <div class="content-inner">
          <slot name="content"></slot>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup></script>

<style scoped>
.main-layout {
  display: flex;
  min-height: 100vh;
  gap: 24px;
  padding: 22px;
  background:
    radial-gradient(circle at top left, rgba(47, 190, 106, 0.08), transparent 22%),
    radial-gradient(circle at right center, rgba(64, 158, 255, 0.08), transparent 18%),
    var(--page-bg);
}

.sidebar-shell {
  width: var(--sidebar-width);
  flex-shrink: 0;
}

.sidebar-card {
  height: calc(100vh - 44px);
  background: linear-gradient(180deg, #ffffff 0%, #fbfefc 100%);
  border: 1px solid rgba(231, 239, 233, 0.9);
  border-radius: 28px;
  box-shadow: var(--shadow-card);
  overflow: hidden;
}

.main-shell {
  min-width: 0;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.header-shell {
  flex-shrink: 0;
}

.header-card {
  display: flex;
  align-items: center;
  min-height: var(--header-height);
  padding: 0 28px;
  background: rgba(255, 255, 255, 0.92);
  border: 1px solid rgba(231, 239, 233, 0.88);
  border-radius: 26px;
  box-shadow: var(--shadow-soft);
  backdrop-filter: blur(14px);
}

.content-shell {
  flex: 1;
  min-height: 0;
  overflow: auto;
}

.content-inner {
  max-width: var(--content-max-width);
  min-height: 100%;
  margin: 0 auto;
  padding: 4px 4px 20px;
}

@media (max-width: 1280px) {
  .main-layout {
    gap: 18px;
    padding: 18px;
  }

  .header-card {
    padding: 0 20px;
  }
}

@media (max-width: 960px) {
  .main-layout {
    flex-direction: column;
    padding: 16px;
  }

  .sidebar-shell {
    width: 100%;
  }

  .sidebar-card {
    height: auto;
  }
}
</style>
