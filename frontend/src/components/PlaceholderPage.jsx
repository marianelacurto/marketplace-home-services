function PlaceholderPage({ title, description, children }) {
  return (
    <div className="card shadow-sm">
      <div className="card-body p-4">
        <h1 className="h3 mb-3">{title}</h1>
        {description ? (
          <p className="text-secondary mb-0">{description}</p>
        ) : null}
        {children}
      </div>
    </div>
  )
}

export default PlaceholderPage
