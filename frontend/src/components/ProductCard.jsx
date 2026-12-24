import headphone1 from "../assets/headphone1.jpg"

function ProductCard() {
    return (
        <div className="product-card">
            <img src={headphone1} alt="헤드폰1" />
            <h3>버즈 헤드폰</h3>
            <p>83000원</p>
        </div>
    )
}

export default ProductCard