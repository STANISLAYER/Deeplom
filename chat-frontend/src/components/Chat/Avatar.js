import React from 'react';

const colors = [
  '#e17076', '#7bc862', '#6ec9cb', '#65aadd',
  '#ee7aae', '#faa774', '#a695e7', '#e0a1a1',
  '#72b1df', '#f4a460', '#87ceeb', '#dda0dd',
];

const Avatar = ({ name, size = 45, style = {}, imageUrl }) => {
  if (imageUrl) {
    return (
      <img
        src={imageUrl}
        alt={name || ''}
        style={{
          width: size,
          height: size,
          minWidth: size,
          borderRadius: '50%',
          objectFit: 'cover',
          ...style,
        }}
      />
    );
  }

  const initials = (name || '?')
    .split(' ')
    .map(w => w[0])
    .join('')
    .toUpperCase()
    .slice(0, 2);

  const colorIndex = (name || '').split('').reduce((acc, c) => acc + c.charCodeAt(0), 0);
  const bgColor = colors[colorIndex % colors.length];

  return (
    <div
      style={{
        width: size,
        height: size,
        minWidth: size,
        borderRadius: '50%',
        background: bgColor,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        color: 'white',
        fontSize: size * 0.38,
        fontWeight: 600,
        letterSpacing: '0.5px',
        ...style,
      }}
    >
      {initials}
    </div>
  );
};

export default Avatar;
