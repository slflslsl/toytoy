import logo from '../assets/logo.png'

function Navbar() {
    return (
        <nav className="navbar">

            <img src={logo} alt="ToyToy 로고" className="logo" />

            <div className="nav-menu">

                <a href="/">홈</a>
                <a href="/products">상품목록</a>
                <a href="/cart">장바구니</a>

            </div>

        </nav>
    )
}

export default Navbar