<template>
  <div style="padding: 20px">
    <h2>猜你想看</h2>

    <el-button @click="load">刷新推荐</el-button>

    <div v-for="v in videos" :key="v.id">
      <h3>{{ v.title }}</h3>

      <video
        :src="v.video_url"
        controls
        width="400"
        @play="watch(v.id)"
      ></video>

      <el-button @click="like(v.id)">点赞</el-button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { getRecommend, likeVideo, watchVideo } from '../api'

const videos = ref([])

async function load() {
  const res = await getRecommend()
  videos.value = res.data
}

function watch(id) {
  watchVideo(id)
}

async function like(id) {
  await likeVideo(id)
  alert('点赞成功')
}

load()
</script>