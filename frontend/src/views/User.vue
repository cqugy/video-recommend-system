<template>
  <div style="padding:20px">
    <h2>个人中心</h2>

    <el-input
      v-model="password"
      placeholder="请输入新密码"
      style="width:300px"
    />

    <br /><br />

    <el-button type="primary" @click="update">
      修改密码
    </el-button>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { updatePassword } from '../api'

const password = ref('')

async function update() {
  if (!password.value) {
    alert('请输入密码')
    return
  }

  const res = await updatePassword({
    password: password.value
  })

  alert(res.data.msg)
}
</script>