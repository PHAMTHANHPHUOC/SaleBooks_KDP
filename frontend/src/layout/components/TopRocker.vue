<template>
    <header>
        <div class="topbar d-flex align-items-center">
            <nav class="navbar navbar-expand">
                <div class="topbar-logo-header">
                    <div class="">
                        <img src="../../assets/images/logo-icon.png" class="logo-icon" alt="logo icon">
                    </div>
                    <div class="">
                        <h4 class="logo-text">Rocker</h4>
                    </div>
                </div>
                <div class="mobile-toggle-menu"><i class='bx bx-menu'></i></div>
                <div class="search-bar flex-grow-1">
                    <div class="position-relative search-bar-box">
                        <input type="text" class="form-control search-control" placeholder="Type to search...">
                        <span class="position-absolute top-50 search-show translate-middle-y"><i
                                class='bx bx-search'></i></span>
                        <span class="position-absolute top-50 search-close translate-middle-y"><i
                                class='bx bx-x'></i></span>
                    </div>
                </div>
                <div class="top-menu ms-auto">
                    <ul class="navbar-nav align-items-center">
                        <li class="nav-item mobile-search-icon ">
                            <a class="nav-link" href="#"> <i class='bx bx-search'></i>
                            </a>
                        </li>
                        <li class="nav-item dropdown dropdown-large">
                            <button  class="btn btn-danger " data-bs-toggle="modal" data-bs-target="#modaldangnhap" @click="Object.assign(khach_hang, v)">Đăng Nhập</button>
                        </li>
                        <li class="nav-item dropdown dropdown-large">
                        <button class="btn btn-danger m-2" data-bs-toggle="modal" data-bs-target="#modaldangky" @click="Object.assign(khach_hang_create, v)" >Đăng Ký</button>
                        </li>
                  
                    </ul>
                </div>
                <div class="user-box dropdown">
                    <a class="d-flex align-items-center nav-link dropdown-toggle dropdown-toggle-nocaret" href="#"
                        role="button" data-bs-toggle="dropdown" aria-expanded="false">
                        <img src="../../assets/images/avatars/avatar-2.png" class="user-img" alt="user avatar">
                    </a>
                    <ul class="dropdown-menu dropdown-menu-end">
                        <li>
                        <router-link class="dropdown-item" to="/profile">
                            <i class="bx bx-user"></i><span>Profile</span>
                        </router-link>
                        </li>
                        <li>
                            <div class="dropdown-divider mb-0"></div>
                        </li>
                        <li><a v-on:click="dangXuat()" class="dropdown-item"><i
                                        class='bx bx-log-out-circle'></i><span>Đăng Xuất</span></a>
                        </li>
                        <li><a v-on:click="dangXuatAll()" class="dropdown-item"><i
                                    class='bx bx-log-out-circle'></i><span>Đăng Xuất Tất Cả</span></a>
                        </li>
                    </ul>
                </div>
            </nav>
        </div>
    </header>
    <div class="modal fade" id="modaldangnhap" data-bs-backdrop="static" data-bs-keyboard="false" tabindex="-1" aria-labelledby="staticBackdropLabel" aria-hidden="true">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h1 class="modal-title fs-5" id="staticBackdropLabel">Đăng Nhập</h1>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">
        <div class="auth-bg">
    <div class="auth-card">
      <canvas ref="effectCanvas" class="effect-canvas"></canvas>
      <form class="auth-form">
        <div class="form-group">
          <label>Email</label>
          <input type="email" v-model="khach_hang.email" placeholder="Nhập vào Email" />
        </div>
        <div class="form-group">
          <label>Mật Khẩu</label>
          <input type="password" v-model="khach_hang.password" placeholder="Nhập vào Mật Khẩu" />
        </div>
      </form>
    </div>
  </div>
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
        <button type="button" class="btn btn-primary" @click="actionDangNhap()" >Đăng Nhập</button>
      </div>
    </div>
  </div>
</div>
    <div class="modal fade" id="modaldangky" data-bs-backdrop="static" data-bs-keyboard="false" tabindex="-1" aria-labelledby="staticBackdropLabel" aria-hidden="true">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h1 class="modal-title fs-5" id="staticBackdropLabel">Đăng Ký</h1>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">
          <div class="auth-bg">
    <div class="auth-card">
      <canvas ref="effectCanvas" class="effect-canvas"></canvas>
      <form class="auth-form">
        <div class="form-group">
          <label>Họ Và Tên</label>
          <input type="text" v-model="khach_hang_create.ho_va_ten" placeholder="Nhập vào họ và tên" />
        </div>
        <div class="form-group">
          <label>Email</label>
          <input type="email" v-model="khach_hang_create.email" placeholder="Nhập vào Email" />
        </div>
        <div class="form-group">
          <label>Số Điện Thoại</label>
          <input type="text" v-model="khach_hang_create.so_dien_thoai" placeholder="Nhập vào Số điện thoại" />
        </div>
        <div class="form-group">
          <label>Mật Khẩu</label>
          <input type="password" v-model="khach_hang_create.password" placeholder="Nhập vào Mật Khẩu" />
        </div>
        <div class="form-group">
          <label>Nhập Lại Mật Khẩu</label>
          <input type="password" v-model="khach_hang_create.re_password" placeholder="Nhập lại Mật Khẩu" />
        </div>
    
      </form>
    </div>
  </div>
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
        <button type="button" class="btn-auth" @click="actionDangKy()">Đăng Ký</button>
      </div>
    </div>
  </div>
</div>
</template>
<script>
import { createToaster } from "@meforma/vue-toaster";
import axios from "axios";
const toaster = createToaster({ position: "top-right" });
export default {
    data() {
        return {
            name_admin            : '',
            khach_hang: {},
            khach_hang_create: {}

        }
    },
    mounted() {
        this.name_admin = localStorage.getItem('ten_admin')
    },
    methods: {
        actionDangKy() {
      axios
        .post('http://127.0.0.1:8000/khach-hang/signup/', this.khach_hang_create, {

          })
        .then((res) => {
          if(res.data.status) {
            toaster.success(res.data.message);
            this.khach_hang_create = {};
          } else {
            toaster.error(res.data.message);
          }
        }); 
    },
        actionDangNhap() {
        axios
        .post('http://127.0.0.1:8000/khach-hang/login/', this.khach_hang,{
        })
        .then((res) => {
          if (res.data.status == 1) {
            console.log(res.data.chia_khoa);
            toaster.success(res.data.message);
            localStorage.setItem('chia_khoa', res.data.chia_khoa);
            localStorage.setItem('ten_kh', res.data.ten_kh);
            this.khach_hang = {};
            this.$router.push('/');
          } else if (res.data.status == 2) {
            toaster.warning(res.data.message);
          } else {
            toaster.error(res.data.message);
          }
        })
    },
        dangXuat() {
            const token = localStorage.getItem("chia_khoa");
            axios
                .post("http://127.0.0.1:8000/logout/", {}, {
                    headers: {
                        Authorization: "Token " + token,
                    },
                })
                .then((res) => {
                    if (res.data.status) {
                        toaster.success(res.data.message);
                        localStorage.setItem("chia_khoa", "");
                        this.$router.push("/");
                    } else {
                        toaster.error(res.data.message);
                    }
                });
        },
        dangXuatAll() {
            const token = localStorage.getItem("chia_khoa");
            axios
                .post("http://127.0.0.1:8000/logout-all/", {}, {
                    headers: {
                        Authorization: "Token " + token,
                    },
                })
                .then((res) => {
                    if (res.data.status) {
                        toaster.success(res.data.message);
                        localStorage.setItem("chia_khoa", "");
                        this.$router.push("/");
                    } else {
                        toaster.error(res.data.message);
                    }
                });
        },
    },
}
</script>
<style>
/* Định dạng cho modal */
.modal-content {
    border-radius: 10px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

/* Định dạng cho tiêu đề modal */
.modal-header {
    border-bottom: none;
    background-color: #f8f9fa;
}

/* Định dạng cho tiêu đề */
.modal-title {
    font-size: 1.5rem;
    color: #333;
}

/* Định dạng cho các nhóm form */
.form-group {
    margin-bottom: 1.5rem;
}

/* Định dạng cho nhãn */
label {
    font-weight: bold;
    color: #555;
}

/* Định dạng cho input */
input[type="email"],
input[type="password"],
input[type="text"] {
    width: 100%;
    padding: 10px;
    border: 1px solid #ced4da;
    border-radius: 5px;
    transition: border-color 0.3s;
}

/* Định dạng cho input khi focus */
input[type="email"]:focus,
input[type="password"]:focus,
input[type="text"]:focus {
    border-color: #007bff;
    outline: none;
}

/* Định dạng cho nút */
.btn {
    border-radius: 5px;
    padding: 10px 20px;
    font-size: 1rem;
}

/* Định dạng cho nút hủy */
.btn-secondary {
    background-color: #6c757d;
    border: none;
}

/* Định dạng cho nút đăng nhập và đăng ký */
.btn-primary,
.btn-auth {
    background-color: #007bff;
    border: none;
}

/* Định dạng cho nút khi hover */
.btn:hover {
    opacity: 0.9;
}

/* Định dạng cho nền của form */
.auth-bg {
    background-color: #f0f2f5;
    padding: 20px;
    border-radius: 10px;
}

/* Định dạng cho card */
.auth-card {
    position: relative;
    padding: 20px;
    border-radius: 10px;
    background-color: white;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

/* Định dạng cho canvas */
.effect-canvas {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: -1;
    border-radius: 10px;
}

</style>