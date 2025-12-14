<template>
  <div class="app">
    <div class="container-fluid py-4">
      <h1 class="text-center mb-4">FastAPI Backend Dashboard</h1>
      
      <div class="row g-4">
        <!-- Health Check Section -->
        <div class="col-12">
          <div class="card shadow-sm">
            <div class="card-header bg-primary text-white">
              <h2 class="card-title mb-0">서버 상태</h2>
            </div>
            <div class="card-body">
              <HealthCheckComponent />
            </div>
          </div>
        </div>
        
        <!-- Example Table Section -->
        <div class="col-12">
          <div class="card shadow-sm">
            <div class="card-body">
              <ExampleTable />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import HealthCheckComponent from './components/HealthCheckComponent.vue'
import ExampleTable from './components/ExampleTable.vue'
</script>

<style scoped>
.app {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 2rem 0;
}

h1 {
  color: white;
  font-size: 2.5rem;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
  margin-bottom: 2rem;
}

.card {
  border: none;
  border-radius: 12px;
}

.card-header {
  border-radius: 12px 12px 0 0 !important;
}
</style>

