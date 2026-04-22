<template>
  <div style="padding: 50px">
    <h2>登录 / 注册</h2>

    <el-input
      v-model="username"
      placeholder="请输入6位账号"
      style="width: 300px; margin-bottom: 10px"
    />

    <el-input
      v-model="password"
      type="password"
      placeholder="请输入密码"
      style="width: 300px; margin-bottom: 10px"
    />

    <br />

    <el-button type="primary" @click="handleLogin">
      登录
    </el-button>

    <el-button @click="handleRegister">
      注册
    </el-button>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { login, register } from '../api'
import { useRouter } from 'vue-router'

const router = useRouter()

const username = ref('')
const password = ref('')

async function handleLogin() {
  if (!username.value || !password.value) {
    alert('请输入账号密码')
    return
  }

  if (username.value.length !== 6) {
    alert('账号必须6位')
    return
  }

  const res = await login({
    username: username.value,
    password: password.value
  })

  if (res.data.code === 200) {
    router.push('/videos')
  } else {
    alert(res.data.msg)
  }
}

async function handleRegister() {
  const res = await register({
    username: username.value,
    password: password.value
  })

  alert(res.data.msg)
}
</script>